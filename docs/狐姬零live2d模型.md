# 狐姬零 Live2D 模型清单

> 数据来源：`FoxHimeZero_Data\resources.assets` 实测 + `图\L2D` 已导出资产
> 交叉验证：见 [狐姬零-分析报告.md](狐姬零-分析报告.md) 第 3.2 节（`level2` 场景字符串）
> 统计时间：2026-10-28 · 共 **6 个模型**（2 个角色 / 6 套建模）

---

## 一、总览

| # | 模型 | 角色 | MOC3 | 参数数 | 贴图 | 动作 | 物理 |
|---|---|---|---|---|---|---|---|
1 | `morichan` | 茉莉 | 216 KB | **47** | 1× 4096² (3.1 MB) | **32 个**（6 组） | ✅ |
2 | `mori_miko` | 茉莉 | 175 KB | 43 | 1× 4096² (5.3 MB) | 0 | ✅ |
3 | `mori_mikoc` | 茉莉 | 199 KB | 41 | 1× 4096² (4.6 MB) | 0 | ✅ |
4 | `mori_mikocfs` | 茉莉 | 200 KB | 41 | 1× 2048² (1.8 MB) | 0 | ✅ |
5 | `mori_suit` | 茉莉 | 191 KB | 43 | 1× 4096² (4.6 MB) | 0 | ✅ |
6 | `ruri_miko` | 琉璃 | 174 KB | 41 | 2× 4096²+2048² (6.2 MB) | 0 | ✅ |

**结论**：只有 `morichan` 自带动作文件，其余 5 个**没有任何 motion3**，只能靠参数驱动或自建动作。

---

## 二、来源与完整性验证

### 2.1 报告里的线索

| 位置 | 内容 |
|---|---|
[分析报告 3.2 节](狐姬零-分析报告.md) | `level2` 场景含 `L2DModel`、`L2DD_mori` / `L2DD_ruri`、`L2DM_mori` / `L2DM_ruri`、参数 `ParamAngleX/Y/Z`、`ParamArmL…` |
[分析报告 5 节](狐姬零-分析报告.md) | 待办：导出 `L2DM_mori` / `L2DD_ruri` 的贴图与模型数据 |

报告只点出 **2 个角色（mori / ruri）**，未列服装变体。

### 2.2 实际扫描结果

在 `resources.assets`（209 MB）里扫 `MOC3` 签名：

```
MOC3 hits: 6
offsets: 208160508, 208381360, 208560352, 208763856, 208968576, 209163760
```

**6 个签名 ↔ 6 个导出目录**，一一对应，没有遗漏。

名称字符串出现次数：`mori` 683、`ruri` 127、`mori_miko` 22、`morichan` 11、
`mori_mikoc` 14、`ruri_miko` 8、`mori_mikocfs` 7、`mori_suit` 7。

### 2.3 导出位置

```
D:\zyxgame\st\steamapps\common\FoxHimeZero\图\L2D\
├─ morichan\      ├─ mori_mikoc\    └─ ruri_miko\
├─ mori_miko\     ├─ mori_mikocfs\
└─ mori_suit\
```

---

## 三、逐个模型详解

### 3.1 morichan（茉莉 · 常服）

**文件**

```
morichan.moc3            216 KB
morichan.model3.json     1.7 KB   ← 原始（含 EyeBlink 绑定）
morichan.pet.model3.json 2.6 KB   ← 桌宠用（清空 EyeBlink、启用 Physics、加 Story 组）
morichan.physics3.json   2.3 KB
morichan.4096/texture_00.png   4096×4096  3.1 MB
motions/                 32 个 motion3
```

**动作组（原始 19 个）**

| 组 | 数量 | 文件 |
|---|---|---|
`Idle` | 3 | `ear_nor` / `ear_nor_l` / `tail_nor` |
`TapHead` | 4 | `ear_shuqi` / `ear_shuqi_jieshu` / `ear_shuqi_huifu` / `ear_shandong` |
`TapBody` | 5 | `ear_dala` / `ear_dala_huifu` / `ear_diluo` / `ear_diluo_huifu` / `ear_doudong` |
`TapTail` | 4 | `tail_shuqi` / `tail_xingfen` / `tail_doudong` / `tail_fangxia` |
`TapFace` | 3 | `anger_hold` / `dizzy` / `ear_xingfen` |

**桌宠版额外 13 个**

| 组 | 数量 | 说明 |
|---|---|---|
`Story` | 13 | `m_01` ~ `m_13`，剧情动作（从游戏里另找的序列） |

**参数（47 个：39 标准 + 8 自定义）**

标准（`PARAM_*` 风格）：

```
PARAM_ANGLE_X/Y/Z, PARAM_BODY_ANGLE_X/Y/Z, PARAM_BASE_X/Y, PARAM_BREATH
PARAM_ARM_L_01/02, PARAM_ARM_R_01/02, PARAM_HAND_L/R, PARAM_LEG_L/R
PARAM_EYE_L_OPEN/R_OPEN, PARAM_EYE_L_SMILE/R_SMILE, PARAM_EYE_FORM, PARAM_EYE_BALL_X/Y/FORM
PARAM_BROW_L_X/Y/ANGLE/FORM, PARAM_BROW_R_X/Y/ANGLE/FORM
PARAM_MOUTH_FORM, PARAM_MOUTH_OPEN_Y
PARAM_CHEEK, PARAM_HAIR_FRONT/BACK/FLUFFY
```

自定义（`Param*` 风格，8 个）：

| 参数 | 作用 |
|---|---|
`ParamEyeA` | 白眼/异色瞳（SDK 曾用来自动眨眼，已解绑） |
`ParamMouthA` | 嘴形变体（生气用） |
`ParamTail` | 尾巴摆动 |
`ParamFoxearL` / `ParamFoxearR` | 狐耳抖动 |
`ParamTear` | 眼泪 |
`ParamStar` | 星环（眩晕） |
`ParamStartRuning` | 星环旋转相位 |

**Groups**：`EyeBlink`(1) / `LipSync`(1) — 桌宠版已把 EyeBlink 清空以接管眨眼。

---

### 3.2 mori_miko（茉莉 · 巫女服 A）

| 项 | 值 |
|---|---|
MOC3 | 175 KB |
参数 | **43** |
贴图 | `mori_miko.4096/texture_00.png` 4096×4096，5.3 MB |
动作 | **0** |
物理 | ✅ `mori_miko.physics3.json` |
Groups | `EyeBlink`(0) / `LipSync`(0) |

参数比基础版多两个：`ParamHat`（帽子）、`ParamTailHide`（尾巴隐藏）。

### 3.3 mori_mikoc（茉莉 · 巫女服 B）

| 项 | 值 |
|---|---|
MOC3 | 199 KB |
参数 | 41 |
贴图 | 4096×4096，4.6 MB |
动作 | 0 |
Groups | `EyeBlink`(0) |

参数为 41 个基础集，**无** `ParamHat` / `ParamTailHide` / `ParamHairFlower`。

### 3.4 mori_mikocfs（茉莉 · 巫女服 C）

| 项 | 值 |
|---|---|
MOC3 | 200 KB |
参数 | 41 |
贴图 | **2048×2048，1.8 MB**（唯一下采样到 2K 的茉莉模型） |
动作 | 0 |
Groups | `EyeBlink`(0) |

参数与 `mori_mikoc` 完全一致 —— 两者差异只在**贴图分辨率/内容**，推测是画质档位或配色变体。

### 3.5 mori_suit（茉莉 · 洋装）

| 项 | 值 |
|---|---|
MOC3 | 191 KB |
参数 | **43** |
贴图 | 4096×4096，4.6 MB |
动作 | 0 |
Groups | `EyeBlink`(0) / `LipSync`(0) |

参数同 `mori_miko`（含 `ParamHat`、`ParamTailHide`）。

### 3.6 ruri_miko（琉璃 · 巫女服）

| 项 | 值 |
|---|---|
MOC3 | 174 KB |
参数 | 41 |
贴图 | **2 张**：`texture_00` 4096×4096 (5.3 MB) + `texture_01` 2048×2048 (0.9 MB) |
动作 | 0 |
Groups | `EyeBlink`(0) |

**唯一有两个贴图文件的模型**，说明琉璃用了分层的第二张贴图（可能是特效/高光层）。

---

## 四、命名规律推断

```
mori   chan   → 茉莉，chan（酱）＝角色名后缀
mori   miko   → 巫女（miko）
mori   mikoc  → 巫女 · 变体 c
mori   mikocfs→ 巫女 · 变体 c-fs（fs 推测 Full/Half Scale 或换色）
mori   suit   → 洋装（suit）
ruri   miko   → 琉璃 · 巫女
```

齐套逻辑：**茉莉 5 套（常服 / 巫女×3 / 洋装），琉璃 1 套（巫女）**。
琉璃没有常服立绘，`ruri` 只出现 127 次（多为剧情脚本引用，非模型）。

---

## 五、参数体系差异（重要）

**两套命名规范并存**：

| 规范 | 使用者 | 示例 |
|---|---|---|
`PARAM_UPPER_SNAKE` | `morichan` | `PARAM_ANGLE_X`、`PARAM_EYE_L_OPEN` |
`ParamCamelCase` | 其余 5 个 | `ParamAngleX`、`ParamEyeLOpen` |

跨模型通用时需要映射（忽略大小写与下划线即可对齐）：

| morichan | 其他 5 个 |
|---|---|
`PARAM_ANGLE_X/Y/Z` | `ParamAngleX/Y/Z` |
`PARAM_BODY_ANGLE_X/Y/Z` | `ParamBodyAngleX/Y/Z` |
`PARAM_BREATH` | `ParamBreath` |
`PARAM_CHEEK` | `ParamCheek` |
`PARAM_EYE_L_OPEN` | `ParamEyeLOpen` |
`PARAM_EYE_L_SMILE` | `ParamEyeLSmile` |
`PARAM_EYE_BALL_X/Y` | `ParamEyeBallX/Y` |
`PARAM_MOUTH_FORM` | `ParamMouthForm` |
`PARAM_MOUTH_OPEN_Y` | `ParamMouthOpenY` |
`PARAM_BROW_L/R_*` | `ParamBrowL/R*` |
`PARAM_HAIR_FRONT/BACK` | `ParamHairFront/Back` |
`PARAM_HAIR_FLUFFY` | **无** |
`ParamFoxearL/R` | `ParamFoxearL/R`（一致） |
`ParamTail` | `ParamTail`（一致） |

**morichan 独有**（其他模型没有）：

- 手臂 4 段：`PARAM_ARM_L_01/02`、`PARAM_ARM_R_01/02`（其他只有 `ParamArmL/R` 单段）
- 手/腿：`PARAM_HAND_L/R`、`PARAM_LEG_L/R`
- 表情特效：`ParamTear`、`ParamStar`、`ParamStartRuning`、`ParamEyeA`、`ParamMouthA`
- 位移：`PARAM_BASE_X/Y`

**其他模型独有**：

- `ParamBust`（胸部）、`ParamHairSide` / `ParamHairSide2` / `ParamHairChest` / `ParamHairFlower`
- `ParamEyeScale`、`ParamMouthScale`（整体缩放）
- `ParamBodyVertical`、`ParamLegChest`、`ParamSkirtWarp`（裙摆变形）
- `ParamHat`（仅 miko/suit）、`ParamTailHide`（仅 miko/suit）

---

## 六、能力对照表

| 能力 | morichan | 其他 5 个 |
|---|---|---|
直播/预算动作 | ✅ 32 个 | ❌ 0 个 |
眨眼 | ✅ `PARAM_EYE_L/R_OPEN` | ✅ `ParamEyeLOpen/ROpen` |
口型 | ✅ `PARAM_MOUTH_OPEN_Y` | ✅ `ParamMouthOpenY` |
视线跟随 | ✅ 头 + 眼球 + 身体 | ✅ 同 |
狐耳 | ✅ `ParamFoxearL/R` | ✅ 同 |
尾巴 | ✅ `ParamTail` | ✅ 同 |
尾巴隐藏 | ❌ | ✅ `ParamTailHide`（miko/suit） |
帽子 | ❌ | ✅ `ParamHat`（miko/suit） |
眼泪 | ✅ `ParamTear` | ❌ |
星环特效 | ✅ `ParamStar` | ❌ |
裙子变形 | ❌ | ✅ `ParamSkirtWarp` |
胸部 | ❌ | ✅ `ParamBust` |
手臂分段控制 | ✅ 4 段 | ❌ 单段 |

---

## 七、使用建议

1. **做桌宠**：`morichan` 是唯一开箱可用的（有动作、有特效参数）。
2. **做换装**：`mori_miko` / `mori_suit` 参数结构一致（43 个），可共用一套驱动代码；
   切换模型只需改 `model3.json` 路径，参数名换 `ParamCamelCase` 风格。
3. **`mori_mikoc` vs `mori_mikocfs`**：参数完全相同，只有贴图分辨率差异 → 可作为**画质档位**（4K 高清 / 2K 省显存）。
4. **`ruri_miko`**：想加琉璃桌宠，它可用，但**必须自建动作或纯参数驱动**（无 motion3）。
5. **跨模型复用驱动**：写参数映射层（第 5 节表格），即可让同一套动画逻辑跑在 6 个模型上 ——
   但 `PARAM_ARM_L_01` 这类分段手臂在旧模型上会失效，需要降级到 `ParamArmL`。

---

## 八、动作组清单（85 个）

> 说明：第三节表格里的“动作 0”指的是**模型目录里没有 motion3 文件**；
> 实际上这 5 个模型共用同一套动作，全部来自 `图\L2D\_motions\`（游戏 `resources.assets` 内 `"Curves"` 共 106 处：
> 21 个属 `morichan`、**85 个属其余 5 个**）。下面按文件名前缀归纳为 8 组。

> 组名是**按文件名前缀归纳**的，不是资源自带字段——游戏里没有 model3.json 的 Motions 映射（`"Motions"` 出现 0 次）。

### 8.1 分组总览

| 组 | 数量 | 内容 |
|---|---|---|
| `face` | 34 | 表情库（眉/眼/嘴/脸红），瞬间定格 |
| `eye` | 10 | 眼睛（闭眼/看方向/转圈） |
| `head` | 8 | 头（点头/摇头/转/歪头） |
| `ear` | 14 | 狐耳（竖起/耷拉/抖动/戴帽/脱帽） |
| `tail` | 6 | 尾巴（竖起/兴奋/隐藏） |
| `mtn` | 9 | 身体（起身/俯身/摇晃/侧身） |
| `breath` | 2 | 呼吸循环 |
| `hair` | 2 | 头发 / 头花 |
| — | **85** | 合计 |

### 8.2 适用模型对照

| 模型 | 完全可播 | 部分可播 | 完全不能 | 缺参数 |
|---|---|---|---|---|
| `mori_miko` | 85 | 0 | 0 | — |
| `mori_suit` | 85 | 0 | 0 | — |
| `mori_mikoc` | 77 | 7 | 1 | ParamHat、ParamTailHide |
| `mori_mikocfs` | 77 | 7 | 1 | ParamHat、ParamTailHide |
| `ruri_miko` | 77 | 7 | 1 | ParamHat、ParamTailHide |

> `mori_miko` 与 `mori_suit` 有 `ParamHat` / `ParamTailHide`，85 个动作全部完整可用；
> 另外 3 个缺这两个参数：`tail_hide` 完全失效，`ear_hat` / `ear_hide` 只能做一半，其余尾巴动作仍可播（只动 `ParamTail`）。

### 8.3 `face` · 34 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `face_chongbai` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 2 | `face_chongbai_xiao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 3 | `face_danyou` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 4 | `face_daqi` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 5 | `face_daqi_dengyan` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 6 | `face_daxiao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 7 | `face_deyi` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 8 | `face_deyi_dajiao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 9 | `face_gandong` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 10 | `face_haoqi` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 11 | `face_jianding` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 12 | `face_jianding_dajiao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 13 | `face_jianding_lianhong` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 14 | `face_jianding_xiaosheng` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 15 | `face_jusang` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 16 | `face_jusang_tanqi` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 17 | `face_kunao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 18 | `face_kunao_xiaosheng` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 19 | `face_kuqi` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 20 | `face_kuqi_lianhong` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 21 | `face_nor` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 22 | `face_nor_sad` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 23 | `face_outu` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 24 | `face_weixiao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 25 | `face_xianqi` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 26 | `face_xiao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 27 | `face_xiaoqi` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 28 | `face_xingfen` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 29 | `face_yiwen` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 30 | `face_yiwen_jiazhong` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 31 | `face_yiwen_jiazhong_dajiao` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 32 | `face_yiwen_jiazhong_lianhong` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 33 | `face_yiwen_jiazhong_zhangzui` | 15 | ≈0.03 | 是 | 全部 5 个 |
| 34 | `face_yiwen_lianhong` | 15 | ≈0.03 | 是 | 全部 5 个 |

### 8.4 `eye` · 10 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `eye_biyan` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 2 | `eye_biyouyan` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 3 | `eye_bizuoyan` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 4 | `eye_nor` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 5 | `eye_xiangshang` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 6 | `eye_xiangxia` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 7 | `eye_xiangyou` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 8 | `eye_xiangzuo` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 9 | `eye_xianqi` | 4 | ≈0.03 | 是 | 全部 5 个 |
| 10 | `eye_zhuandong` | 4 | 4 | 是 | 全部 5 个 |

### 8.5 `head` · 8 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `head_diantou` | 1 | 0.83 | 是 | 全部 5 个 |
| 2 | `head_ditou` | 3 | ≈0.03 | 是 | 全部 5 个 |
| 3 | `head_nor` | 3 | ≈0.03 | 是 | 全部 5 个 |
| 4 | `head_yaotou` | 1 | 1.33 | 是 | 全部 5 个 |
| 5 | `head_youwaitou` | 3 | ≈0.03 | 是 | 全部 5 个 |
| 6 | `head_youzhuan` | 3 | ≈0.03 | 是 | 全部 5 个 |
| 7 | `head_zuowaitou` | 3 | ≈0.03 | 是 | 全部 5 个 |
| 8 | `head_zuozhuan` | 3 | ≈0.03 | 是 | 全部 5 个 |

### 8.6 `ear` · 14 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `ear_dala` | 2 | ≈0.03 | 是 | 全部 5 个 |
| 2 | `ear_dala_huifu` | 2 | 0.5 | 是 | 全部 5 个 |
| 3 | `ear_diluo` | 2 | ≈0.03 | 是 | 全部 5 个 |
| 4 | `ear_diluo_huifu` | 2 | 0.5 | 是 | 全部 5 个 |
| 5 | `ear_doudong` | 2 | 1.5 | 是 | 全部 5 个 |
| 6 | `ear_hat` | 3 | ≈0.03 | 是 | mori_miko、mori_suit 完整；其余部分（缺 ParamHat） |
| 7 | `ear_hide` | 3 | ≈0.03 | 是 | mori_miko、mori_suit 完整；其余部分（缺 ParamHat） |
| 8 | `ear_nor` | 2 | 13.33 | 是 | 全部 5 个 |
| 9 | `ear_nor_l` | 2 | 13.33 | 是 | 全部 5 个 |
| 10 | `ear_shandong` | 2 | 0.67 | 是 | 全部 5 个 |
| 11 | `ear_shuqi` | 2 | 0.67 | 是 | 全部 5 个 |
| 12 | `ear_shuqi_huifu` | 2 | 0.5 | 是 | 全部 5 个 |
| 13 | `ear_shuqi_jieshu` | 2 | ≈0.03 | 是 | 全部 5 个 |
| 14 | `ear_xingfen` | 2 | 1.4 | 是 | 全部 5 个 |

### 8.7 `tail` · 6 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `tail_doudong` | 2 | 0.67 | 是 | mori_miko、mori_suit 完整；其余部分（缺 ParamTailHide） |
| 2 | `tail_fangxia` | 2 | ≈0.03 | 是 | mori_miko、mori_suit 完整；其余部分（缺 ParamTailHide） |
| 3 | `tail_hide` | 1 | ≈0.03 | 是 | mori_miko、mori_suit 完整；其余不可用 |
| 4 | `tail_nor` | 2 | ≈0.03 | 是 | mori_miko、mori_suit 完整；其余部分（缺 ParamTailHide） |
| 5 | `tail_shuqi` | 2 | ≈0.03 | 是 | mori_miko、mori_suit 完整；其余部分（缺 ParamTailHide） |
| 6 | `tail_xingfen` | 2 | 1 | 是 | mori_miko、mori_suit 完整；其余部分（缺 ParamTailHide） |

### 8.8 `mtn` · 9 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `mtn_fushen` | 2 | 0.83 | 是 | 全部 5 个 |
| 2 | `mtn_idle` | 0 | ≈0.03 | 是 | 全部 5 个 |
| 3 | `mtn_idle_youceshen` | 1 | ≈0.03 | 是 | 全部 5 个 |
| 4 | `mtn_qishen` | 2 | 0.83 | 是 | 全部 5 个 |
| 5 | `mtn_shake` | 1 | 0.9 | 是 | 全部 5 个 |
| 6 | `mtn_shake_huishou` | 3 | 0.9 | 是 | 全部 5 个 |
| 7 | `mtn_shakeh` | 3 | 0.9 | 是 | 全部 5 个 |
| 8 | `mtn_shakeleft` | 3 | 1.5 | 是 | 全部 5 个 |
| 9 | `mtn_shakeright` | 3 | 1.5 | 是 | 全部 5 个 |

### 8.9 `breath` · 2 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `breath_nor` | 1 | 8.33 | 是 | 全部 5 个 |
| 2 | `breath_nor_l` | 1 | 8.33 | 是 | 全部 5 个 |

### 8.10 `hair` · 2 个

| # | 动作 | 曲线数 | 时长(s) | Loop | 适用模型 |
|---|---|---|---|---|---|
| 1 | `hair_flower` | 1 | ≈0.03 | 是 | 全部 5 个 |
| 2 | `hair_nor` | 1 | ≈0.03 | 是 | 全部 5 个 |

### 8.11 字段说明

| 字段 | 含义 |
|---|---|
| 曲线数 | motion3 里 `Curves` 的数量，即同时驱动的参数条数 |
| 时长 | `Meta.Duration`；`≈0.03` 表示瞬间定格（单帧关键帧） |
| Loop | `Meta.Loop`，**85 个全部为 true**（何时停止由代码控制） |
| 适用模型 | 该动作的曲线 ID 是否都能在模型参数表里找到 |

---

*清单由茉莉（灵狐）为阿源整理 · 数据全部来自本地资源的实测扫描，未运行游戏程序*
