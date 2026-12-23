"""Bàn tay lơ lửng (quy tắc B): lớp riêng, ghép cạnh thân khi nhân vật thao tác. Gốc toạ độ = tâm bàn tay."""
from khung import *
VB_TAY = (-32, -32, 64, 64)
def _khoi(da, day, net):
    """day: các đường ngón (path, bề dày); viền ngoài liền một khối."""
    a = ''.join(L(d, w+4, INK) for d, w in day)
    b = ''.join(L(d, w, da) for d, w in day)
    return a+b+L(net, 1.6)
def nam(da):
    d = 'M-19 -5C-19 -12 -13 -15 -8 -13C-5 -17 2 -18 5 -14C9 -17 16 -15 17 -9C21 -7 21 1 19 5C20 12 13 17 6 16C-2 19 -14 17 -17 11C-20 7 -21 0 -19 -5Z'
    return P(d, da, 2)+L('M-8 -12C-10 -6 -10 0 -8 5M1 -13C-1 -7 -1 -1 1 4M10 -13C9 -8 9 -4 10 -1M-17 6C-14 9 -10 9 -8 5C-6 9 -1 9 1 4C3 6 5 6 7 4M19 4C14 -1 7 0 4 5C2 9 5 12 10 11', 1.7)
def mo(da):
    return _khoi(da, [('M-4 6L-3 8', 21), ('M-11 4L-15 -10', 6.6), ('M-5 0L-6.5 -17', 6.8), ('M1.5 0L2.5 -17', 6.8), ('M7 2L11 -12', 6.4), ('M4 10L15 3', 7)], 'M-8 8Q-2 12 4 7M-8.6 -1V-3M-2 -2V-4M4.4 -1V-3')
def chi(da):
    d = [('M-7 1L-5 3', 22), ('M0 -6L20 -8', 7), ('M-2 0H7', 7), ('M-3 6H6', 7), ('M-5 11H3', 6.4)]
    return _khoi(da, d, 'M2 -2.4H8M2 3.2H8M0 8.8H6M-9 -8C-4 -12 2 -8 1 -3')
def cam(da):
    d = [('M-6 1L-5 3', 21), ('M-2 -7H9', 7), ('M-2 -1H11', 7), ('M-2 5H10', 7), ('M-4 11H7', 6.4), ('M-9 -6L3 -13', 7)]
    return _khoi(da, d, 'M2 -4H11M2 2H12M2 8H10M-3 -7.4L4 -11')
def ngua(da):
    d = [('M-8 3H4', 11), ('M2 0L18 -5', 6), ('M3 4L20 1', 6), ('M0 8L15 7', 6), ('M-9 0L-6 -11', 6.6)]
    return _khoi(da, d, 'M6 1.6L15 -.8M6 6L14 5.2M-6 1Q-1 5 5 4')
def gay(da):
    d = [('M-4 -5L-2 -4', 19), ('M-10 0L-11 11', 6), ('M-4 2L-3.5 15', 6.2), ('M2.5 2L5 14', 6.2), ('M7 -2L13 8', 6), ('M4 -8L16 -5', 6.4)]
    return _khoi(da, d, 'M-7.2 3V6M-.6 5V8M5.4 3L6.4 6')
DANG = {'nam': ('Nắm', nam), 'mo': ('Mở', mo), 'chi': ('Chỉ', chi), 'cam': ('Cầm', cam), 'ngua': ('Ngửa, đỡ đồ', ngua), 'gay-dan': ('Gảy đàn', gay)}
DA = {'nu': '#E8C2AB', 'nam': '#E5BEAF', 'gia': '#D8A89F', 'sam': '#CFAF99', 'phan': '#F2E5DC', 'den': '#A07A62'}
def tay(dang, da): return svg('', DANG[dang][1](DA[da]), VB_TAY)
