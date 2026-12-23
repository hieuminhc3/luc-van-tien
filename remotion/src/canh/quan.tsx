import type {TenNV} from '../lib/tai-nguyen';
import {N} from './chung';

/** Hàng quân đứng hai bên đường, xa nhỏ gần lớn. */
export const Quan = ({ai, mo = 1}: {ai: TenNV; mo?: number}) => <>{[[640, 690, 0.36], [1270, 690, 0.36], [540, 740, 0.46], [1370, 740, 0.46], [420, 810, 0.6], [1490, 810, 0.6], [270, 910, 0.8], [1640, 910, 0.8]].map(([x, y, c], i) => <N key={i} ai={ai} x={x} y={y} co={c} huong={i % 2 ? 'trai' : 'phai'} mo={mo} />)}</>;
