#!/usr/bin/env python3
"""狐姬零 Live2D 查看器 · 带动作的服务端

在 D:\\ 根上提供静态文件，并额外提供虚拟 model3.json：
  /vm/<model>.model3.json   ← 把 _motions 里的 85 个动作按前缀注入成 Motions 组

这样浏览器里可以直接 model.motion('face', 3) 播放，不用改游戏目录里的任何文件。
"""
import os
import json
import collections
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote

ROOT = 'D:\\'
L2D = r'D:\zyxgame\st\steamapps\common\FoxHimeZero\图\L2D'
MOTIONS = os.path.join(L2D, '_motions')

# 模型名 → (moc3 文件名, 贴图相对路径列表, 物理文件名)
MODELS = {
    'mori_miko':    ('mori_miko.moc3', ['mori_miko.4096/texture_00.png'], 'mori_miko.physics3.json'),
    'mori_mikoc':   ('mori_mikoc.moc3', ['mori_mikoc.4096/texture_00.png'], 'mori_mikoc.physics3.json'),
    'mori_mikocfs': ('mori_mikocfs.moc3', ['mori_mikocfs.2048/texture_00.png'], 'mori_mikocfs.physics3.json'),
    'mori_suit':    ('mori_suit.moc3', ['mori_suit.4096/texture_00.png'], 'mori_suit.physics3.json'),
    'ruri_miko':    ('ruri_miko.moc3', ['ruri_miko.4096/texture_00.png', 'ruri_miko.2048/texture_01.png'],
                     'ruri_miko.physics3.json'),
}

GROUP_ORDER = ['face', 'eye', 'head', 'ear', 'tail', 'mtn', 'breath', 'hair']


def motion_groups():
    groups = collections.defaultdict(list)
    if os.path.isdir(MOTIONS):
        for f in sorted(os.listdir(MOTIONS)):
            if not f.endswith('.motion3.json'):
                continue
            g = f.split('_')[0]
            if g in GROUP_ORDER:
                groups[g].append(f)
    return groups


def enc_path(abs_path):
    """本地绝对路径 → 服务器 URL 路径（相对 ROOT，中文段百分号编码）"""
    rel = os.path.relpath(abs_path, ROOT).replace('\\', '/')
    if rel.startswith('../'):
        raise ValueError('outside root: ' + abs_path)
    out = []
    for seg in rel.split('/'):
        if all(ord(c) < 128 for c in seg):
            out.append(seg)
        else:
            enc = ''
            for ch in seg:
                if ord(ch) < 128:
                    enc += ch
                else:
                    enc += ''.join('%%%02X' % b for b in ch.encode('utf-8'))
            out.append(enc)
    return '/' + '/'.join(out)


def tex_dir_fix(model, tex):
    """贴图目录名可能不是 .4096，按实际存在的目录校正"""
    base = os.path.join(L2D, model)
    d = os.path.dirname(tex)
    if os.path.isdir(os.path.join(base, d)):
        return tex
    # 找同目录下唯一以 texture 开头的 png
    for name in os.listdir(base):
        if os.path.isdir(os.path.join(base, name)) and name.startswith('.'):
            continue
        p = os.path.join(base, name)
        if os.path.isdir(p) and name.lower().startswith(model.lower()):
            return name + '/' + os.path.basename(tex)
    return tex


def build_model3(model):
    moc, texs, phys = MODELS[model]
    base = os.path.join(L2D, model)
    groups = motion_groups()

    def url(rel):
        return enc_path(os.path.join(base, rel))

    motions = {}
    for g in GROUP_ORDER:
        if not groups.get(g):
            continue
        motions[g] = [{'File': enc_path(os.path.join(MOTIONS, f)),
                       'FadeInTime': 0.2, 'FadeOutTime': 0.2} for f in groups[g]]

    data = {
        'Version': 3,
        'FileReferences': {
            'Moc': url(moc),
            'Textures': [url(tex_dir_fix(model, t)) for t in texs],
            'Physics': url(phys),
            'Motions': motions,
        },
        'Groups': [],
    }
    return data


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def do_GET(self):
        if self.path.startswith('/vm/'):
            name = unquote(self.path[len('/vm/'):])
            if name.endswith('.model3.json'):
                model = name[:-len('.model3.json')]
                if model in MODELS:
                    try:
                        body = json.dumps(build_model3(model), ensure_ascii=False).encode('utf-8')
                    except Exception as e:  # noqa: BLE001
                        self.send_error(500, str(e))
                        return
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json; charset=utf-8')
                    self.send_header('Content-Length', str(len(body)))
                    self.send_header('Cache-Control', 'no-store')
                    self.end_headers()
                    self.wfile.write(body)
                    return
            self.send_error(404, 'unknown model')
            return
        super().do_GET()

    def do_HEAD(self):
        if self.path.startswith('/vm/'):
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            return
        super().do_HEAD()

    def log_message(self, fmt, *args):  # 安静一点
        if '/vm/' in (args[0] if args else ''):
            print('[vm]', *(args[:2]))


if __name__ == '__main__':
    port = 8848
    print('serving D:\\  +  /vm/<model>.model3.json')
    print('viewer: http://127.0.0.1:%d/dsh/mori-pet/viewer/index.html' % port)
    groups = motion_groups()
    print('motions:', {g: len(v) for g, v in groups.items()}, 'total', sum(len(v) for v in groups.values()))
    ThreadingHTTPServer(('127.0.0.1', port), Handler).serve_forever()
