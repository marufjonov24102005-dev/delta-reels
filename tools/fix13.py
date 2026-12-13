import subprocess, numpy as np, sys
from PIL import Image, ImageFont, ImageDraw
FD='/usr/share/fonts/opentype/inter/'
F46=ImageFont.truetype(FD+'InterDisplay-ExtraBold.otf',46)
F130=lambda s: ImageFont.truetype(FD+'InterDisplay-ExtraBold.otf',max(8,int(round(130*s))))
OLD="Kecha javob A — 83. Birliklar 5 + 8 = 13.".split(' ')
NEW="Kecha javob B — 83. Birliklar 5 + 8 = 13.".split(' ')
YEL=np.array([248,228,140]); WHT=np.array([255,255,255]); GRY=np.array([153,160,177]); NAVY=np.array([36,47,74])
def layout(words):
    full=' '.join(words); tw=F46.getlength(full); x0=(1080-tw)/2; out=[]
    for i,w in enumerate(words):
        pre=' '.join(words[:i])+(' ' if i else '')
        x=x0+F46.getlength(pre); out.append((x,F46.getlength(w),w))
    return out
LO=layout(OLD); LN=layout(NEW)
src=sys.argv[1]; dst=sys.argv[2]; audio=sys.argv[3]
W,H=1080,1920
def reader():
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        yield np.frombuffer(b,dtype=np.uint8).reshape(H,W,3).copy()
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',audio,'-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-c:a','copy','-shortest',dst],stdin=subprocess.PIPE)
bg=None; clean=None
def classify(fr,x0,x1):
    reg=fr[1498:1562,int(x0):int(x1)+1].astype(int)
    c=[]
    for col in (YEL,WHT,GRY):
        c.append((np.abs(reg-col).sum(2)<40).sum())
    return int(np.argmax(c)) if max(c)>6 else None
Y_OFF=-10
for i,fr in enumerate(reader()):
    t=i/30
    if i==0: bg=fr.copy()
    if i==12: clean=fr.copy()   # t=0.4 clean (no big text yet)
    if t>=0.1 and t<=2.9:
        # --- caption bar ---
        p=fr[1495,100].astype(int)
        a=min(1,max(0,np.abs(p-bg[1495,100].astype(int)).sum()/max(1,np.abs(NAVY-bg[1495,100].astype(int)).sum())))
        if a>0.15:
            states=[classify(fr,x,x+w) for x,w,_ in LO]
            fill=fr[1495,100].astype(np.uint8)
            fr[1492:1568,125:955]=fill
            im=Image.new('RGBA',(W,200),(0,0,0,0)); d=ImageDraw.Draw(im)
            last=2
            for (x,w,wd),s in zip(LN,states):
                if s is None: s=last
                last=s
                col=[tuple(YEL),tuple(WHT),tuple(GRY)][s]
                d.text((x,30),wd,font=F46,fill=col+(255,))
            arr=np.array(im)
            # vertical placement: paste so text baseline matches (calibrated Y0)
            Y0=1480+ (Y_OFF if 'Y_OFF' in globals() else 0)
            sub=fr[Y0:Y0+200,:,:].astype(float)
            al=(arr[...,3:4]/255.0)*a
            fr[Y0:Y0+200]=np.clip(sub*(1-al)+arr[...,:3]*al,0,255).astype(np.uint8)
    # --- big text "B = 83" ---
    if 0.47<=t<=3.16:
        if t<0.9: y0,y1=538,752
        else: y0,y1=538,(708 if t<2.85 else 706)
        fr[y0:y1,60:1020]=clean[y0:y1,60:1020]
        if t<0.87:
            pr=min(1,max(0,(t-0.47)/0.4)); e=pr**4; sc=2.2-1.2*e; al=e; dy=0
        elif t<2.89: sc=1; al=1; dy=0
        else:
            pr=min(1,(t-2.89)/0.25); e=1-(1-pr)**2; sc=1; al=1-e; dy=-40*e
        ft=F130(sc); txt='B = 83'
        bb=ft.getbbox(txt); tw=bb[2]-bb[0]; th=bb[3]-bb[1]
        cx,cy=538.5,638.5+dy
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        d.text((cx-tw/2-bb[0],cy-th/2-bb[1]),txt,font=ft,fill=(15,118,110,255))
        arr=np.array(im)
        # restrict to patch rows
        al3=(arr[y0:y1,:,3:4]/255.0)*al
        fr[y0:y1]=np.clip(fr[y0:y1]*(1-al3)+arr[y0:y1,:,:3]*al3,0,255).astype(np.uint8)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait()
