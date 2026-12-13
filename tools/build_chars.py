import numpy as np, io, base64, json, glob
from PIL import Image
CFG={'fl':(12,76,16),'bl':(12,70,16),'ck':(12,70,16),'st':(12,70,16)}
POSE=['fl','bl','ck','st','rb','rp','rk']
def bbox(im): return im.getchannel('A').point(lambda v:255 if v>25 else 0).getbbox()
def load(k,n): 
    im=Image.open(f'seg/{k}_{n:03d}.png').convert('RGBA'); return im
def uri(im): b=io.BytesIO(); im.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
A={}
def edge_ok(im):
    b=bbox(im); return b and b[1]>3 and b[3]<im.height-3 and b[0]>3 and b[2]<im.width-3
def norm(im,H):
    b=bbox(im); c=im.crop(b); s=H/c.height; return c.resize((max(1,int(c.width*s)),H),Image.LANCZOS)
report={}
for k,(w0,w1,pmax) in CFG.items():
    ns=[n for n in range(w0,min(w1,76)+1,2) if edge_ok(load(k,n))]
    fr=[norm(load(k,n),128) for n in ns]
    sm=[np.array(f.resize((48,96)).convert('RGBA')).astype(float) for f in fr]
    best=None
    for p in range(6,min(pmax,len(fr)-4)+1):
        d=np.mean([np.abs(sm[j]-sm[j+p]).mean() for j in range(len(fr)-p)])
        if best is None or d<best[0]: best=(d,p)
    p=best[1]; start=0
    sel=fr[start:start+p]; cw=max(f.width for f in sel)+2
    S=Image.new('RGBA',(cw*p,128))
    for i,f in enumerate(sel): S.paste(f,(i*cw+(cw-f.width)//2,0),f)
    A['walk_'+k]=uri(S); A['walkW_'+k]=cw; A['walkN_'+k]=p
    report[k]=(len(ns),p,cw)
for k in POSE:
    # poses
    cands=[n for n in range(96,153,8) if edge_ok(load(k,n))] or list(range(96,153,8))
    info=[(n,bbox(load(k,n))) for n in cands]
    # airborne = smallest bottom coordinate relative to image; use highest feet (min bottom)
    jn=min(info,key=lambda t:t[1][3]); 
    an=max([t for t in info if t[1][3]>=max(x[1][3] for x in info)-8] or info,key=lambda t:t[1][3]-t[1][1])
    A['jump_'+k]=uri(norm(load(k,jn[0]),122)); A['atk_'+k]=uri(norm(load(k,an[0]),136))
    report[k+'_pose']=(jn[0],an[0])
print(report)
json.dump(A,open('A_chars.json','w'))
rows=POSE
T=Image.new('RGB',(1500,len(rows)*135),(70,110,160))
for r,k in enumerate(rows):
    if 'walk_'+k in A:
        im=Image.open(io.BytesIO(base64.b64decode(A['walk_'+k].split(',')[1]))).convert('RGBA'); im.thumbnail((1180,128)); T.paste(im,(0,r*135),im)
    x=1190
    for q in ('jump_','atk_'):
        j=Image.open(io.BytesIO(base64.b64decode(A[q+k].split(',')[1]))).convert('RGBA');j.thumbnail((150,128));T.paste(j,(x,r*135),j);x+=150
T.save('walkqa.png')
