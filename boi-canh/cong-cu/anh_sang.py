"""Hậu kỳ cố định theo mục 4. Đầu vào RGB ngày, trước hạt và tối góc."""
import numpy as np
from PIL import Image

def hau_ky(anh,kieu='ngay',trang=(960,178,109),san=660):
    p=np.array(anh,dtype='f')
    h,w=p.shape[:2]
    y,x=np.ogrid[:h,:w]
    r2=((x/w-.5)**2+(y/h-.5)**2)*2
    toi=1-.105*r2**1.45
    hat=np.random.default_rng(124).integers(-3,4,(h,w),dtype='int8')
    if kieu=='dem-trang':
        p*=np.array([.381,.495,.774],dtype='f')
        a,b,r=trang
        dist=np.hypot(x-a,y-b)
        halo=np.exp(-np.maximum(0,dist-r)/54)
        p+=halo[:,:,None]*[42,41,28]
        hat_sang=np.exp(-((x-a)/465)**2-((y-h*.8)/210)**2)*np.clip((y-san)/36,0,1)
        p+=hat_sang[:,:,None]*[13,16,20]
        t=np.clip(r+.5-dist,0,1)[:,:,None]
        p=p*(1-t)+np.array([224,216,204])*t
    elif kieu=='hoang-tan':
        lum=p@np.array([.299,.587,.114],dtype='f')
        p=(p*.70+lum[:,:,None]*.30)*[.77,.875,.97]
    p=p*toi[:,:,None]+hat[:,:,None]
    return Image.fromarray(np.clip(p.round(),0,255).astype('uint8'))

def so_do(im):
    p=np.asarray(im,dtype='f')
    y,x=np.ogrid[:1080,:1920]
    vung=((x>422)&(x<1498)&(y>454)&(y<1048))|((x>480)&(x<1440)&(y>54)&(y<238))
    for m in (~vung,(x>422)&(x<1498)&(y>486)&(y<950)):
        a=p[m]
        lum=a@np.array([.299,.587,.114],dtype='f')
        print('RGB',a.mean(0,dtype='d').round(1),'Y, std, S%',round(float(lum.mean()),1),round(float(lum.std()),1),round(float(100*(1-a.min(1)/a.max(1).clip(1)).mean()),1))

