"""Vẽ đường M/L/Q/C tuyệt đối, tô mảng và khử răng cưa bằng Pillow."""
from math import sin, cos, radians, hypot, ceil
from contextlib import contextmanager
import re
from PIL import Image, ImageDraw
INK='332922'
class Tranh:
    def __init__(self,nen,s=3):
        self.s=s
        self.img=Image.new('RGB',(1920*s,1080*s),'#'+nen)
        self.draw=ImageDraw.Draw(self.img)
        self.map=lambda x,y:(round(x*s),round(y*s))
    def xuat(self):
        return self.img.resize((1920,1080),Image.Resampling.LANCZOS)
    @contextmanager
    def bien(self,func):
        old=self.map
        self.map=lambda x,y:old(*func(x,y))
        try: yield
        finally: self.map=old
    def dat(self,x,y,k=1,goc=0,sy=None):
        a=radians(goc)
        u,v=cos(a),sin(a)
        h=k if sy is None else sy
        return self.bien(lambda i,j:(x+i*k*u-j*h*v,y+i*k*v+j*h*u))
    def ve(self,pts,mau=None,net=INK,d=4):
        if isinstance(pts,str):
            it=iter(re.findall(r'[MLQC]|-?\d+(?:\.\d+)?',pts))
            pts=[]
            def pair():return (float(next(it)),float(next(it)))
            for op in it:
                if op in ('M','L'):pts.append(pair())
                elif op in ('Q','C'):
                    a,b=pts[-1]
                    c,e=pair()
                    f,g=pair() if op=='C' else (c,e)
                    h,i=pair()
                    n=min(96,max(6,ceil((hypot(c-a,e-b)+hypot(f-c,g-e)+hypot(h-f,i-g))**.5*2)))
                    for j in range(1,n+1):
                        t=j/n
                        r=1-t
                        w=(r**3,3*r*r*t,3*r*t*t,t**3) if op=='C' else (r*r,2*r*t,0,t*t)
                        pts.append((a*w[0]+c*w[1]+f*w[2]+h*w[3],b*w[0]+e*w[1]+g*w[2]+i*w[3]))
                else:pts.append((float(op),float(next(it))))
        p=[self.map(*xy) for xy in pts]
        if mau:
            self.draw.polygon(p,'#'+mau)
            p.append(p[0])
        if net and d>0:
            width=round(d*self.s)
            self.draw.line(p,'#'+net,width,joint='curve')
            for x,y in [p[0],p[-1]]:
                self.draw.circle((x,y),width/2,'#'+net)
    def oval(self,x,y,a,b,mau,net=INK,d=4):
        n=max(16,min(128,round(6*max(a,b)**.5)))
        self.ve([(x+a*cos(i*6.283185/n),y+b*sin(i*6.283185/n)) for i in range(n)],mau,net,d)
    def hop(self,x,y,w,h,*args):
        self.ve([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],*args)
    def duong(self,p,c=INK,d=4): self.ve(p,None,c,d)
    def mang(self,p,c): self.ve(p,c,None)

