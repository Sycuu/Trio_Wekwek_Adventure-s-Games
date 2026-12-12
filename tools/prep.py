from PIL import Image, ImageDraw
import numpy as np, glob, io, base64, json
from collections import deque
def uri(im):
    b=io.BytesIO(); im.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def hard(im):
    a=np.array(im.convert('RGBA')); a[:,:,3]=np.where(a[:,:,3]>60,255,0); return Image.fromarray(a)
def bbox(im): return im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()
A={}
# player
L=lambda d:[hard(Image.open(f)) for f in sorted(glob.glob(f'w/{d}/*.png'))]
walk=L('walk')[:12]; bbs=[bbox(f) for f in walk]
y0=min(b[1] for b in bbs); y1=max(b[3] for b in bbs); s=128/(y1-y0)
cw=int(max(b[2]-b[0] for b in bbs)*s)+2
strip=Image.new('RGBA',(cw*12,128))
for i,(f,b) in enumerate(zip(walk,bbs)):
    c=f.crop(b); c=c.resize((max(1,int(c.width*s)),max(1,int(c.height*s))),Image.LANCZOS)
    x=i*cw+(cw-c.width)//2; y=int((b[1]-y0)*s); strip.paste(c,(x,y),c)
A['walk']=uri(strip); A['walkW']=cw
idle=L('idle'); 
b0=bbox(idle[0]); s2=128/(b0[3]-b0[1])
def front(i):
    f=idle[i]; b=bbox(f); c=f.crop(b); return c.resize((int(c.width*s2),int(c.height*s2)),Image.LANCZOS)
for k,i in [('idle',0),('jump',25),('atk',19)]: A[k]=uri(front(i))
# enemies
def cut(path,crop=None,shadow=False):
    im=Image.open(path).convert('RGBA'); 
    if crop: im=im.crop(crop)
    a=np.array(im); h,w=a.shape[:2]
    white=(a[:,:,:3].min(axis=2)>235)
    seen=np.zeros((h,w),bool); q=deque([(0,0),(0,w-1),(h-1,0),(h-1,w-1)])
    for p in list(q): seen[p]=True
    while q:
        y,x=q.popleft()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            ny,nx=y+dy,x+dx
            if 0<=ny<h and 0<=nx<w and not seen[ny,nx] and white[ny,nx]: seen[ny,nx]=True;q.append((ny,nx))
    a[seen,3]=0
    if shadow:
        g=(abs(a[:,:,0].astype(int)-a[:,:,1])<8)&(a[:,:,0]>100)&(a[:,:,0]<190); g[:1090]=False; a[g,3]=0
    im=Image.fromarray(a); im=im.crop(bbox(im)); return im
g=cut('/mnt/user-data/uploads/a5fa52cf-74a6-45ac-94c9-69f008dcfa17.jpeg')
m=cut('/mnt/user-data/uploads/WhatsApp_Image_2026-12-12_at_17_40_51.jpeg',(4,4,732,1300),True)
for k,im,h in [('ghost',g,110),('man',m,140)]:
    A[k]=uri(im.resize((int(im.width*h/im.height),h),Image.LANCZOS)); A[k+'W']=int(im.width*h/im.height); A[k+'H']=h
# green key
def key(im):
    a=np.array(im.convert('RGB')).astype(int); r,g_,b=a[:,:,0],a[:,:,1],a[:,:,2]
    gr=g_-np.maximum(r,b); al=np.clip(1-(gr-25)/70,0,1)
    out=np.dstack([r,np.minimum(g_,np.maximum(r,b)+ (gr>0)*0+ np.where(gr>0,0,gr)+0) if False else g_,b]).astype('uint8')
    out[:,:,1]=np.where(gr>0,np.maximum(r,b),g_)
    return Image.fromarray(np.dstack([out,(al*255).astype('uint8')]),'RGBA')
fire=[key(Image.open(f)) for f in sorted(glob.glob('w/fire/*.png'))[:40]]
print([bbox(f) for f in fire[:12]])
sm=[key(Image.open(f)) for f in sorted(glob.glob('w/smoke/*.png'))]
print([bbox(f) for f in sm[::8]])
import pickle; pickle.dump((A,),open('A.pkl','wb'))
fire[4].save('f4.png'); sm[0].save('s0.png')

def strip_of(frames,width,h=None):
    bs=[bbox(f) for f in frames]; x1=max(b[2] for b in bs); y0=min(b[1] for b in bs); y1=max(b[3] for b in bs)
    x0=min(b[0] for b in bs)
    sc=width/(x1-x0); fh=int((y1-y0)*sc)+1
    S=Image.new('RGBA',(width*len(frames),fh))
    for i,f in enumerate(frames):
        c=f.crop((x0,y0,x1,y1)).resize((width,fh),Image.LANCZOS); S.paste(c,(i*width,0))
    return S,fh
fs,fh=strip_of(fire[7:11],96); A['fire']=uri(fs); A['fireW']=96; A['fireH']=fh; A['fireN']=4
ss,sh=strip_of([sm[i] for i in range(0,30,3)],160); A['smoke']=uri(ss); A['smokeW']=160; A['smokeH']=sh; A['smokeN']=10
json.dump(A,open('A.json','w'))
print({k:(len(v) if isinstance(v,str) else v) for k,v in A.items()})
sheet=Image.new('RGB',(1500,420),(60,90,140))
x=0
for k in ['walk','idle','jump','atk','ghost','man','fire','smoke']:
    im=Image.open(io.BytesIO(base64.b64decode(A[k].split(',')[1]))).convert('RGBA')
    im.thumbnail((700 if k in('walk','smoke') else 200,200)); sheet.paste(im,(x%1500,(x//1500)*210),im); x+=im.width+10
sheet.save('check.png')
