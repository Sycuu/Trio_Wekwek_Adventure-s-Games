import numpy as np, io, base64, json, math, subprocess, glob, os
from PIL import Image
from scipy import ndimage
U='/mnt/user-data/uploads/'; W=lambda s:U+f'WhatsApp_Image_2026-12-13_at_{s}.jpeg'
A=json.load(open('A3.json')); A.pop('fire',None); A.update(json.load(open('A_chars.json')))
def uri(im): b=io.BytesIO(); im.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def bbox(im): return im.getchannel('A').point(lambda v:255 if v>25 else 0).getbbox()
def rm_bg(path,mode,thr,largest=False,src=None):
    a=np.array((src or Image.open(path)).convert('RGBA'))
    m=(a[:,:,:3].max(axis=2)<thr) if mode=='black' else (a[:,:,:3].min(axis=2)>thr)
    lab,n=ndimage.label(m); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    a[np.isin(lab,list(edge)),3]=0
    if largest:
        l2,n2=ndimage.label(a[:,:,3]>0); sz=ndimage.sum(np.ones_like(l2),l2,range(1,n2+1)); a[l2!=(1+int(np.argmax(sz))),3]=0
    im=Image.fromarray(a); return im.crop(bbox(im))
def fit(im,h=None,w=None):
    if w: h=int(im.height*w/im.width)
    else: w=int(im.width*h/im.height)
    return im.resize((w,h),Image.LANCZOS)
STILL={'fl':'11_46_25','bl':'11_46_2','ck':'11_46_222','st':'11_46_22','rb':'11_46_233','rk':'11_46_27','rp':'11_46_2634'}
stills={}
for k,f in STILL.items():
    im=fit(rm_bg(W(f),'white',238,True),h=128); stills[k]=im; A['id_'+k]=uri(im)
# cutout walk for red characters
def cutout(still,N=8):
    Wd,H=still.size; hip=int(.585*H); upper=still.crop((0,0,Wd,hip)); legs=still.crop((0,hip,Wd,H)); bb=legs.getchannel('A').getbbox(); cx=(bb[0]+bb[2])//2
    parts=[(legs.crop((0,0,cx,legs.height)),0,1),(legs.crop((cx,0,Wd,legs.height)),cx,-1)]
    cw,ch=Wd+40,H+20; S=Image.new('RGBA',(cw*N,ch)); pad=40
    for i in range(N):
        ph=2*math.pi*i/N; bob=-round(3*abs(math.sin(ph))); ox=20
        F=Image.new('RGBA',(cw,ch)); 
        for part,x0,sg in parts:
            ang=sg*13*math.sin(ph); lift=-round(5*max(0,sg*math.sin(ph)))
            tmp=Image.new('RGBA',(part.width+2*pad,part.height+2*pad)); tmp.paste(part,(pad,pad))
            r=tmp.rotate(ang,resample=Image.BICUBIC,center=(pad+part.width/2,pad)); F.paste(r,(ox+x0-pad,10+hip+bob+lift-pad),r)
        F.paste(upper,(ox,10+bob),upper); S.paste(F,(i*cw,0))
    return S,cw,ch
for k in ('rb','rp','rk'):
    S,cw,ch=cutout(stills[k]); A['walk_'+k]=uri(S); A['walkW_'+k]=cw; A['walkN_'+k]=8; A['walkH_'+k]=ch
for k in ('fl','bl','ck','st'): A['walkH_'+k]=128
# props
A['cb']=uri(fit(rm_bg(W('13_13_492'),'white',238),h=150))
A['shield']=uri(fit(rm_bg(W('13_13_49'),'white',240),h=110))
mk=Image.open(W('13_13_4923')).convert('RGB'); A['bmarket']=uri(fit(rm_bg(None,'black',40,src=mk.crop((0,0,1600,410))),w=440)); A['bbeli']=uri(fit(rm_bg(None,'black',40,src=mk.crop((0,410,1600,800))),w=300))
# grenade (green screen)
os.makedirs('gr',exist_ok=True)
if not glob.glob('gr/*.png'): subprocess.run(['ffmpeg','-v','error','-y','-i',U+'Grenade_animation_green_screen_e7cf1cfc_t0_5-4_5_1080p.mp4','-vf','scale=960:-1','gr/%03d.png'])
def key(f):
    a=np.array(Image.open(f).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]; gr=g-np.maximum(r,b); al=np.clip(1-(gr-30)/60,0,1)
    g2=np.where(gr>0,np.maximum(r,b),g); return Image.fromarray(np.dstack([r,g2,b,al*255]).astype('uint8'),'RGBA')
fr=sorted(glob.glob('gr/*.png')); print(len(fr))
info=[]
for i,f in enumerate(fr):
    k=key(f); b=bbox(k); info.append((i,b)); 
print([(i,(b[2]-b[0])*(b[3]-b[1]) if b else 0) for i,b in info][60:])
A['_gfr']=len(fr)
json.dump(A,open('A4.json','w'))
print(sorted(k for k in A if k.startswith(('id_','walk_','cb','shield','bmarket','bbeli'))))
