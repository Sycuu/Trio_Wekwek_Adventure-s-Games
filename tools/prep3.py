from PIL import Image
import numpy as np, io, base64, json, subprocess, glob, os
from scipy import ndimage
U='/mnt/user-data/uploads/'
A=json.load(open('A2.json')); A.pop('sfx',None)
def uri(im,fmt='PNG',**k):
    b=io.BytesIO(); im.save(b,fmt,**k); return f'data:image/{fmt.lower()};base64,'+base64.b64encode(b.getvalue()).decode()
def bbox(im): return im.getchannel('A').point(lambda v:255 if v>25 else 0).getbbox()
def rm_bg(path,mode,thr):
    a=np.array(Image.open(path).convert('RGBA'))
    m=(a[:,:,:3].max(axis=2)<thr) if mode=='black' else (a[:,:,:3].min(axis=2)>thr)
    lab,n=ndimage.label(m); edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    a[np.isin(lab,list(edge)),3]=0
    im=Image.fromarray(a); return im.crop(bbox(im))
def fit(im,h=None,w=None):
    if w: h=int(im.height*w/im.width)
    else: w=int(im.width*h/im.height)
    return im.resize((w,h),Image.LANCZOS)
# enemies
W=lambda s:U+f'WhatsApp_Image_2026-12-12_at_{s}.jpeg'
for k,p,m,t,h in [('sp',U+'laba_laba_sunda.jpeg','white',238,100),('mu',U+'mummi.jpeg','white',238,135),('wz',W('20_04_25'),'white',238,120),('kn',W('20_04_223'),'white',238,145),('bs',W('20_04_242'),'white',238,250),('rd',W('20_04_24'),'black',22,130),('tc',W('20_04_26'),'black',40,145),('ts',W('20_04_263'),'black',30,190)]:
    A[k]=uri(fit(rm_bg(p,m,t),h=h))
# level buttons
A['blevel']=uri(fit(rm_bg(W('20_04_23'),'black',40),w=440))
g=Image.open(W('20_04_233')).convert('RGB'); cw,ch=g.width//4,g.height//2
for i in range(8):
    c=g.crop(((i%4)*cw,(i//4)*ch,(i%4+1)*cw,(i//4+1)*ch)); c.save('cell.png'); A[f'n{i+1}']=uri(fit(rm_bg('cell.png','black',40),w=120))
# green-screen frames
def frames(mp4):
    d='fr_'+str(abs(hash(mp4))%9999); os.makedirs(d,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,f'{d}/%03d.png']); return sorted(glob.glob(d+'/*.png'))
def key(f):
    a=np.array(Image.open(f).convert('RGB')).astype(int); r,g_,b=a[...,0],a[...,1],a[...,2]
    gr=g_-np.maximum(r,b); al=np.clip(1-(gr-35)/50,0,1)
    g2=np.where(gr>0,np.maximum(r,b),g_); o=np.dstack([r,g2,b,(al*255)]).astype('uint8'); im=Image.fromarray(o,'RGBA')
    l,n=ndimage.label(o[...,3]>40)
    if n>1:
        sz=ndimage.sum(np.ones_like(l),l,range(1,n+1)); o[...,3]=np.where(l==1+int(np.argmax(sz)),o[...,3],0); im=Image.fromarray(o,'RGBA')
    return im
def walk(mp4):
    fs=frames(mp4); ims=[key(f) for f in fs[6:]]
    sm=[np.array(i.crop(bbox(i)).resize((48,96)).convert('RGBA')).astype(float) for i in ims]
    best=min(range(14,40),key=lambda p:np.mean([np.abs(sm[j]-sm[j+p]).mean() for j in range(0,min(40,len(sm)-p))]))
    idx=[round(k*best/12) for k in range(12)]; sel=[ims[i] for i in idx]; bb=[bbox(i) for i in sel]
    y0=min(b[1] for b in bb);y1=max(b[3] for b in bb);s=128/(y1-y0);cw=int(max(b[2]-b[0] for b in bb)*s)+2
    S=Image.new('RGBA',(cw*12,128))
    for i,(f,b) in enumerate(zip(sel,bb)):
        c=f.crop(b);c=c.resize((max(1,int(c.width*s)),max(1,int(c.height*s))),Image.LANCZOS);S.paste(c,(i*cw+(cw-c.width)//2,int((b[1]-y0)*s)),c)
    print(mp4[-30:],'period',best,'cell',cw); return S,cw,s,ims
def pose(ims,n,s):
    f=ims[n]; c=f.crop(bbox(f)); return c.resize((int(c.width*s),int(c.height*s)),Image.LANCZOS)
fsb=frames(U+'Membuat_video_animasi_lompat_97ab6da6_t4_3-7_3.mp4'); fsp=frames(U+'Membuat_video_animasi_lompat_tinggi_8dd88af6_t0_8-5.mp4')
for key_,wm,jf,jn,an in [('b',U+'Create_2D_walking_animation_9d3be048_t1-8.mp4',fsb,10,0),('p',U+'Creating_2D_walking_animation_f43907de_t1_1-8.mp4',fsp,40,10)]:
    S,cw,s,_=walk(wm); A['walk_'+key_]=uri(S); A['walkW_'+key_]=cw
    A['jump_'+key_]=uri(pose([key(f) for f in (jf[jn-1:jn+2] if False else [jf[jn]])],0,s)); A['atk_'+key_]=uri(pose([key(jf[an])],0,s))
# audio
def mp3(src,name,extra=[]):
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,*extra,'-ac','1','-ar','24000','-b:a','40k',name+'.mp3']); A[name]='data:audio/mpeg;base64,'+base64.b64encode(open(name+'.mp3','rb').read()).decode()
mp3(U+'Hihu.ogg','a_shoot');mp3(U+'hihuu_panjang.ogg','a_die');mp3(U+'goublog.ogg','a_kill')
mp3(U+'backsound.mpeg','a_bgm',['-t','170','-af','afade=t=out:st=167:d=3'])
json.dump(A,open('A3.json','w'))
print({k:(len(v)//1024 if isinstance(v,str) else v) for k,v in A.items() if k[0] in 'abjnstmkrwpsuA' and isinstance(v,str)})
S=Image.new('RGB',(1700,330),(70,110,160));x=0
for k in ['sp','mu','wz','kn','bs','rd','tc','ts','jump_b','atk_b','jump_p','atk_p','blevel','n1','n8']:
    im=Image.open(io.BytesIO(base64.b64decode(A[k].split(',')[1]))).convert('RGBA');im.thumbnail((190,300));S.paste(im,(x,10),im);x+=im.width+6
S.save('check3.png')
W2=[Image.open(io.BytesIO(base64.b64decode(A[k].split(',')[1]))).convert('RGBA') for k in ['walk_b','walk_p']]
T=Image.new('RGB',(max(i.width for i in W2),270),(70,110,160))
for j,i in enumerate(W2): T.paste(i,(0,j*135),i)
T.save('walkcheck.png')
