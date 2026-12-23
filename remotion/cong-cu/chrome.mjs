// Tìm trình duyệt để vẽ ảnh: biến CHROME nếu có đặt, không thì Chrome hoặc Edge đã cài trên máy.
// Không thấy thì trả về undefined, Remotion sẽ tự tải một bản riêng.
import fs from 'node:fs';
import path from 'node:path';

const {env} = process, NOI = {
  win32: [env.ProgramFiles, env['ProgramFiles(x86)'], env.LOCALAPPDATA].filter(Boolean).flatMap((d) => [path.join(d, 'Google/Chrome/Application/chrome.exe'), path.join(d, 'Microsoft/Edge/Application/msedge.exe')]),
  darwin: ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge'],
  linux: ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'],
};
export const CHROME = env.CHROME || (NOI[process.platform] ?? []).find((f) => fs.existsSync(f));
