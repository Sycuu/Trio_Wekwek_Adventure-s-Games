from PIL import Image
import numpy as np, io, base64, json, colorsys
from collections import deque
from scipy import ndimage
U='/mnt/user-data/uploads/'
def uri(im,fmt='PNG',**k):
    b=io.BytesIO(); im.save(b,fmt,**k); return f'data:image/{fmt.lower()};base64,'+base64.b64encode(b.getvalue()).decode()
A=json.load(open('A.json'))
def trim(im):
    bb=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); return im.crop(bb)
def rm_bg(path,mode,thr,largest=False,allwhite=False):
    a=np.array(Image.open(path).convert('RGBA'))
    m=(a[:,:,:3].max(axis=2)<thr) if mode=='black' else (a[:,:,:3].min(axis=2)>thr)
    lab,n=ndimage.label(m); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bgm=np.isin(lab,list(edge))
    if allwhite: bgm|=a[:,:,:3].min(axis=2)>247
    a[bgm,3]=0
    if largest:
        l2,n2=ndimage.label(a[:,:,3]>0); sz=ndimage.sum(np.ones_like(l2),l2,range(1,n2+1)); a[l2!=(1+int(np.argmax(sz))),3]=0
    return trim(Image.fromarray(a))
def fit(im,w=None,h=None):
    if w: h=int(im.height*w/im.width)
    else: w=int(im.width*h/im.height)
    return im.resize((w,h),Image.LANCZOS)
for k,f,h in [('cpink','48',128),('cblack','49',128)]:
    A[k]=uri(fit(rm_bg(U+f'WhatsApp_Image_2026-12-12_at_18_34_{f}.jpeg','white',238,True),h=h))
bt=lambda s:U+f'WhatsApp_Image_2026-12-12_at_{s}.jpeg'
for k,s,w in [('bjump','18_34_49__2_',330),('bfire','18_34_49__3_',330),('bstart','18_34_50',440),('bchar','18_34_50__1_',440),('binfo','18_34_50__2_',440),('bset','18_34_51',440)]:
    A[k]=uri(fit(rm_bg(bt(s),'black',40),w=w))
ar=rm_bg(bt('18_34_49__1_'),'black',40); mid=ar.width//2
for k,box in [('bleft',(0,0,mid,ar.height)),('bright',(mid,0,ar.width,ar.height))]:
    A[k]=uri(fit(trim(ar.crop(box)),w=170))
A['logo']=uri(fit(rm_bg(bt('19_06_27'),'black',40),w=760))
A['sushi']=uri(fit(rm_bg(U+'WhatsApp_Image_2026-12-12_at_18_34_51__1_.jpeg','white',235),w=90))
A['key']=uri(fit(rm_bg(U+'WhatsApp_Image_2026-12-12_at_18_34_51__2_.jpeg','white',235,allwhite=True),h=60).convert('RGBA'))
A['dclosed']=uri(fit(rm_bg(bt('18_34_52'),'white',240),h=130))
A['dopen']=uri(fit(rm_bg(bt('18_34_52__1_'),'white',240),h=130))
A['dexit']=uri(fit(rm_bg(bt('18_34_52__2_'),'white',240),h=170))
bg=Image.open(bt('19_09_26')).convert('RGB').resize((1280,720),Image.LANCZOS)
A['bg']=uri(bg,'JPEG',quality=78)
# tinted fire strips
src=Image.open(io.BytesIO(base64.b64decode(A['fire'].split(',')[1]))).convert('RGBA')
def hue(im,deg):
    a=np.array(im).astype(float)/255; r,g,b=a[...,0],a[...,1],a[...,2]
    mx=a[...,:3].max(-1);mn=a[...,:3].min(-1);d=mx-mn+1e-9
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))/6
    h=(h+deg/360)%1;s=np.where(mx>0,d/(mx+1e-9),0);v=mx
    i=(h*6).astype(int)%6;f=h*6-np.floor(h*6);p=v*(1-s);q=v*(1-f*s);t=v*(1-(1-f)*s)
    out=np.zeros_like(a[...,:3])
    for k,(rr,gg,bb) in enumerate([(v,t,p),(q,v,p),(p,v,t),(p,q,v),(t,p,v),(v,p,q)]):
        m=i==k;out[m,0]=rr[m];out[m,1]=gg[m];out[m,2]=bb[m]
    return Image.fromarray((np.dstack([out,a[...,3]])*255).astype('uint8'),'RGBA')
A['fire0']=A['fire'];A['fire1']=uri(hue(src,170));A['fire2']=uri(hue(src,290))
# sfx
import subprocess
subprocess.run(['ffmpeg','-v','error','-y','-i',U+'ssstik_io_1797074993747_mp3.mpeg','-ac','1','-b:a','48k','sfx.mp3'])
A['sfx']='data:audio/mpeg;base64,'+base64.b64encode(open('sfx.mp3','rb').read()).decode()
json.dump(A,open('A2.json','w'))
print({k:(len(v)//1024 if isinstance(v,str) else v) for k,v in A.items()})
from PIL import ImageDraw
S=Image.new('RGB',(1500,300),(70,110,160));x=0
for k in ['cpink','cblack','bjump','bfire','bstart','bleft','bright','sushi','key','dclosed','dopen','dexit','fire1','fire2']:
    im=Image.open(io.BytesIO(base64.b64decode(A[k].split(',')[1]))).convert('RGBA');im.thumbnail((200,200));S.paste(im,(x,10),im);x+=im.width+8
S.save('check2.png')
