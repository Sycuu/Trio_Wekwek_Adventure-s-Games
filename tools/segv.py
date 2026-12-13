import sys,os,time,subprocess,numpy as np
from PIL import Image
from rembg import new_session, remove
from scipy import ndimage
U='/mnt/user-data/uploads/'
V={'rb':'2d_animation_walking_and_jumping_84491d83_1080p.mp4','fl':'2d_animation_walking_and_jumping_f3059c9d_1080p.mp4','rp':'2d_character_walking_and_jumping_c2c8f4b2_1080p.mp4','rk':'Creating_2d_walking_jumping_anim__753947be_1080p.mp4','ck':'Membuat_animasi_2D_bergerak_cc478714_1080p.mp4','st':'Membuat_animasi_berjalan_dan_mel__6469f133_1080p.mp4','bl':'Membuat_video_animasi_berjalan_l__254de237_1080p.mp4'}
WALK=list(range(12,78,2)); JUMP=list(range(96,156,8))
def frames_of(k):
    d=f'raw/{k}'
    if not os.path.isdir(d):
        os.makedirs(d); subprocess.run(['ffmpeg','-v','error','-y','-i',U+V[k],'-vf','select=between(n\\,10\\,160)','-vsync','0','-start_number','10',f'{d}/%03d.png'])
    return d
def seg(k,n,sess):
    out=f'seg/{k}_{n:03d}.png'
    if os.path.exists(out): return False
    im=Image.open(f'raw/{k}/{n:03d}.png').convert('RGB'); w,h=im.size
    if w>h: im=im.crop((w//2-480,0,w//2+480,h)); s=0.5
    else: s=0.34
    im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    o=remove(im,session=sess); a=np.array(o); l,c=ndimage.label(a[...,3]>100)
    if c>1:
        sz=ndimage.sum(np.ones_like(l),l,range(1,c+1)); a[...,3]=np.where(l==1+int(np.argmax(sz)),a[...,3],0)
    Image.fromarray(a).save(out); return True
if __name__=='__main__':
    ks=sys.argv[1].split(','); budget=float(sys.argv[2]); t0=time.time(); sess=new_session('isnet-anime'); done=0
    for k in ks:
        frames_of(k)
        for n in WALK+JUMP:
            if time.time()-t0>budget: print('budget hit',k,n,'done',done); raise SystemExit
            if seg(k,n,sess): done+=1
        print(k,'complete',round(time.time()-t0))
    print('all complete',done)
