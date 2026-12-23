"""Hàm dùng chung cho con vật và đồ vật. Nét, màu lấy từ bộ vẽ nhân vật để ghép vào nhau không lệch."""
import sys
from math import sin, cos, radians
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'nhan-vat'/'cong-cu'))
from khung import P, L, E, G, INK, N, NN, tron, dam, nhat
from toc_mu import hoa
VG, GO, GIAY, DO, NGOC = '#D9AE52', '#8A5A3C', '#F3E7CB', '#A8322C', '#A9D6BE'
DS = {}
def them(loai, ma, ten, khung, bien_the, ti_le=1.0):
    """khung: (x, y, rộng, cao); ti_le: 1 đơn vị ở đây bằng mấy đơn vị trên hình nhân vật."""
    DS[ma] = dict(loai=loai, ten=ten, khung=khung, bt=bien_the, ti_le=ti_le)
def cat(ma, d, s): return f'<clipPath id="{ma}"><path d="{d}"/></clipPath><g clip-path="url(#{ma})">{s}</g>'
def hop(d, m, trong='', w=N, ma='c'):
    """Hình có nét vẽ bên trong bị cắt gọn theo viền."""
    return P(d, m, 0)+cat(ma, d, trong)+P(d, 'none', w)
def R(x, y, w, h, r, m, net=N): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{m}" '+(f'stroke="{INK}" stroke-width="{net}"/>' if net else '/>')
def day(d, w, m, net=2): return L(d, w+2*net)+L(d, w, m)
def bong(x, y, a, b=6): return (f'<radialGradient id="bg"><stop offset="0" stop-color="{INK}" stop-opacity=".4"/><stop offset=".6" stop-color="{INK}" stop-opacity=".26"/><stop offset="1" stop-color="{INK}" stop-opacity="0"/></radialGradient>'+E(x, y, a, b, 'url(#bg)'))
def toi(d, o=.16): return P(d, INK, 0, them=f'opacity="{o}"')
def sang(d, w=3, o=.5): return L(d, w, '#FFFFFF', f'opacity="{o}"')
def chu(x, y, t, c, m=INK, font="'MingLiU','SimSun',serif", dam_=True, them=''):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{c}" font-weight="{"bold" if dam_ else "normal"}" fill="{m}" text-anchor="middle" {them}>{t}</text>'
def chu_doc(x, y, t, c, m=INK, cach=1.12, **k): return ''.join(chu(x, round(y+i*c*cach, 1), z, c, m, **k) for i, z in enumerate(t))
VIET = "'Palatino Linotype','Times New Roman',serif"
def lua(x, y, k=1, quang=26):
    return (f'<radialGradient id="ql"><stop offset="0" stop-color="#FFD27A" stop-opacity=".6"/><stop offset="1" stop-color="#FFB04A" stop-opacity="0"/></radialGradient>'+E(x, y-8*k, quang*k, quang*k, 'url(#ql)')
            + G(P('M0 0C-8 -2 -8 -11 -3 -16C-1 -19 0 -23 -1 -27C7 -21 9 -12 7 -6C6 -2 4 0 0 0Z', '#F2913A', 1.6)+P('M0 -1C-4 -3 -3 -9 .5 -14C4 -9 4 -3 0 -1Z', '#FFE48A', 0), f'translate({x} {y}) scale({k})'))
