import {Config} from '@remotion/cli/config';
// @ts-ignore: file mjs không có khai báo kiểu
import {CHROME} from './cong-cu/chrome.mjs';

Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(92);
Config.setConcurrency(4);
if (CHROME) Config.setBrowserExecutable(CHROME);
// Studio mặc định giữ sẵn mọi cảnh chưa tới lượt trong trang, phim 661 khuôn hình thì phát chỉ còn 2 hình/giây.
// 0 = chỉ dựng cảnh đang xem. Không ảnh hưởng tới bản xuất.
Config.setSequenceActivityLimit(0);
