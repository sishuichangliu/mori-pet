const { app, BrowserWindow } = require('electron');
const fs = require('fs');
const path = require('path');

app.setPath('userData', path.join(__dirname, '..', '.tmp', 'viewer-profile'));

const URL = process.env.VIEWER_URL || 'http://127.0.0.1:8848/dsh/mori-pet/viewer/index.html';
const OUT = process.env.VIEWER_OUT || path.join(__dirname, '..', '.tmp', 'viewer.png');

app.whenReady().then(async () => {
  const win = new BrowserWindow({
    width: 940, height: 780, show: true,
    webPreferences: { nodeIntegration: false, contextIsolation: true }
  });
  win.webContents.on('console-message', (_e, level, msg) => console.log('[page]', msg));
  win.webContents.on('did-fail-load', (_e, code, desc) => console.log('[fail]', code, desc));
  await win.loadURL(URL);
  await new Promise(r => setTimeout(r, 8000));
  try {
    const img = await win.webContents.capturePage();
    fs.mkdirSync(path.dirname(OUT), { recursive: true });
    fs.writeFileSync(OUT, img.toPNG());
    console.log('saved', OUT);
  } catch (e) {
    console.log('capture fail', e.message);
  }
  app.quit();
});
