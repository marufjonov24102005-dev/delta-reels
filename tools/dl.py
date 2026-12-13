import numpy as np, cv2, math, subprocess, os, re, wave, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
HERE=os.path.dirname(os.path.abspath(__file__))
PLATE=np.array(Image.open(HERE+'/assets/plate.png').convert('RGB'))
FD='/usr/share/fonts/opentype/inter/'
FW={'x':'InterDisplay-ExtraBold.otf','b':'InterDisplay-Bold.otf','sb':'InterDisplay-SemiBold.otf','m':'InterDisplay-Medium.otf','k':'InterDisplay-Black.otf'}
_fc={}
def font(w,s):
    k=(w,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(FD+FW[w],int(s))
    return _fc[k]
NAVY=(20,33,61); GREY=(95,104,125); TEAL=(15,118,110); ORANGE=(234,88,12); RED=(220,38,38); PURPLE=(109,40,217); GREEN=(22,163,74); WHITE=(255,255,255); BLUE=(37,99,235)
COL={'o':(249,115,22),'g':(15,118,110),'r':(220,38,38),'b':(37,99,235),'n':NAVY,'y':(245,176,30),'p':(124,58,237),'w':WHITE,'k':GREY}
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def eo(x): return 1-(1-x)**3
def eback(x):
    c1=1.70158;c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
def pre(rgba):  # premultiply
    a=rgba[...,3:4].astype(np.float32)/255.
    out=np.concatenate([rgba[...,:3].astype(np.float32)*a,a*255.],axis=2)
    return out.astype(np.uint8)
def runs_of(s,defc):
    out=[];pos=0
    for m in re.finditer(r'\{(\w):([^}]*)\}',s):
        if m.start()>pos: out.append((s[pos:m.start()],defc))
        out.append((m.group(2),COL[m.group(1)])); pos=m.end()
    if pos<len(s): out.append((s[pos:],defc))
    return out
def text_img(s,w='x',size=80,color=NAVY,track=-0.02,align='center',lh=1.12,pad=12):
    lines=s.split('\n'); ft=font(w,size); trk=track*size
    L=[]
    for ln in lines:
        rs=runs_of(ln,color); width=0; segs=[]
        for t,c in rs:
            segs.append((t,c,width)); width+=ft.getlength(t)+trk*len(t)
        L.append((segs,width))
    mw=max(x[1] for x in L); hh=int(size*lh)
    im=Image.new('RGBA',(int(mw)+2*pad,hh*len(L)+2*pad),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,(segs,width) in enumerate(L):
        x0=pad+({'center':(mw-width)/2,'left':0,'right':mw-width}[align])
        for t,c,off in segs:
            if track==0: d.text((x0+off,pad+i*hh),t,font=ft,fill=c+(255,))
            else:
                for j,ch in enumerate(t):
                    xx=x0+off+ft.getlength(t[:j])+trk*j
                    d.text((xx,pad+i*hh),ch,font=ft,fill=c+(255,))
    return im
def fit_text(s,w,maxw,size,minsize=36,**kw):
    while size>minsize:
        im=text_img(s,w,size,**kw)
        if im.width<=maxw: return im
        size-=4
    return text_img(s,w,minsize,**kw)
def rr(w,h,r,fill,shadow=0,border=None,bw=0):
    p=shadow*3 if shadow else 4
    im=Image.new('RGBA',(w+2*p,h+2*p),(0,0,0,0))
    if shadow:
        sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((p,p+shadow*.7,p+w,p+h+shadow*.7),r,fill=(20,33,61,70))
        im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(shadow)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((p,p,p+w,p+h),r,fill=fill+(255,) if len(fill)==3 else fill)
    if border: d.rounded_rectangle((p,p,p+w,p+h),r,outline=border,width=bw)
    return im
def pill(s,bg,fg=WHITE,size=46,padx=44,pady=14,w='x',bolt=False):
    t=text_img(s,w,size,fg,track=-0.01,pad=0); tw,th=t.size
    ex=int(size*0.9) if bolt else 0
    bw=tw+2*padx+ex; bh=th+2*pady; im=rr(bw,bh,bh//2,bg,shadow=8); p=im.width-bw
    p//=2; im.alpha_composite(t,(p+padx+ex,p+pady))
    if bolt:
        d=ImageDraw.Draw(im); bx=p+padx; by=p+pady+2; hs=th
        pts=[(bx+.62*ex,by),(bx+.05*ex,by+.58*hs),(bx+.42*ex,by+.58*hs),(bx+.30*ex,by+hs),(bx+.95*ex,by+.38*hs),(bx+.55*ex,by+.38*hs)]
        d.polygon(pts,fill=(255,255,255,255))
    return im
SPR={}
def sprite(name,height):
    k=(name,height)
    if k not in SPR:
        im=Image.open(f'{HERE}/assets/{name}.png').convert('RGBA'); r=height/im.height
        SPR[k]=im.resize((max(1,int(im.width*r)),height),Image.LANCZOS)
    return SPR[k]
# ---------- compositing ----------
def blit(cv,pm,cx,cy,alpha=1.,scale=1.,rot=0.):
    if alpha<=.003 or scale<=.01: return
    h,w=pm.shape[:2]
    if rot==0:
        if abs(scale-1)>.004: pm=cv2.resize(pm,(max(1,int(w*scale)),max(1,int(h*scale))),interpolation=cv2.INTER_AREA if scale<1 else cv2.INTER_LINEAR)
        hh,ww=pm.shape[:2]
    else:
        ang=math.radians(rot); nw=int((abs(w*math.cos(ang))+abs(h*math.sin(ang)))*scale)+2; nh=int((abs(h*math.cos(ang))+abs(w*math.sin(ang)))*scale)+2
        M=cv2.getRotationMatrix2D((w/2,h/2),rot,scale); M[0,2]+=nw/2-w/2; M[1,2]+=nh/2-h/2
        pm=cv2.warpAffine(pm,M,(nw,nh),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0)); hh,ww=pm.shape[:2]
    x0=int(round(cx-ww/2)); y0=int(round(cy-hh/2)); x1=x0+ww; y1=y0+hh
    sx0=max(0,-x0); sy0=max(0,-y0); ex=min(W,x1); ey=min(H,y1); x0=max(0,x0); y0=max(0,y0)
    if ex<=x0 or ey<=y0: return
    src=pm[sy0:sy0+(ey-y0),sx0:sx0+(ex-x0)].astype(np.float32); a=src[...,3:4]/255.*alpha
    roi=cv2.UMat.get(cv2.UMat(cv[y0:ey,x0:ex])) if False else cv[y0:ey,x0:ex]
    out=roi.astype(np.float32)*(1-a)+src[...,:3]*alpha
    cv[y0:ey,x0:ex]=np.clip(out,0,255).astype(np.uint8)
class El:
    def __init__(s,img,cx,cy,t0,t1=None,enter='pop',dur=.4,exit='fade',xdur=.25,rot=0.,z=0,bob=0.,delay=0.,hold_scale=1.):
        s.pm=pre(np.array(img)) if not isinstance(img,np.ndarray) else img
        s.cx,s.cy,s.t0,s.t1,s.enter,s.dur,s.exit,s.xdur,s.rot,s.z,s.bob,s.hs=cx,cy,t0,t1,enter,dur,exit,xdur,rot,z,bob,hold_scale
    def draw(s,cv,t):
        if t<s.t0: return
        if s.t1 is not None and t>s.t1+s.xdur: return
        p=clamp((t-s.t0)/s.dur) if s.dur>0 else 1.; a=1.;sc=s.hs;dx=dy=0.
        e=s.enter
        if e=='pop': a=clamp(p*2.5); sc=s.hs*(0.5+0.5*eback(p))
        elif e=='fade': a=eo(p)
        elif e=='rise': a=eo(p); dy=60*(1-eo(p))
        elif e=='drop': a=eo(p); dy=-70*(1-eo(p))
        elif e=='left': a=eo(p); dx=-420*(1-eo(p))
        elif e=='right': a=eo(p); dx=420*(1-eo(p))
        elif e=='stamp': q=p**3; a=q; sc=s.hs*(2.2-1.2*q)
        elif e=='snap': a=1.; sc=s.hs*(1+0.12*(1-eo(p)))
        elif e=='none': pass
        if s.t1 is not None and t>s.t1:
            q=clamp((t-s.t1)/s.xdur); a*=1-q
            if s.exit=='up': dy-=40*q
        if s.bob: dy+=s.bob*math.sin((t-s.t0)*3.2)
        blit(cv,s.pm,s.cx+dx,s.cy+dy,a,sc,s.rot)
class Cap:
    """karaoke caption bar; segs=[(t0,t1,text)]"""
    def __init__(s,segs,y=1480): s.segs=segs; s.y=y; s.cache={}
    def bar(s,i,state):
        k=(i,state)
        if k in s.cache: return s.cache[k]
        txt=s.segs[i][2]; words=txt.split(' '); ft=font('x',46)
        # wrap
        lines=[[]]; cur=0; maxw=880
        for wd in words:
            ww=ft.getlength(wd+' ')
            if cur+ww>maxw and lines[-1]: lines.append([]); cur=0
            lines[-1].append(wd); cur+=ww
        widths=[sum(ft.getlength(w+' ') for w in l)-ft.getlength(' ') for l in lines]
        bw=int(max(widths))+90; bh=len(lines)*58+40
        im=rr(bw,bh,34,(35,46,75),shadow=0); p=(im.width-bw)//2; d=ImageDraw.Draw(im)
        idx=0
        for li,l in enumerate(lines):
            x=p+(bw-widths[li])/2
            for wd in l:
                st=state[idx] if idx<len(state) else 2
                col=[(248,228,140),(255,255,255),(153,160,177)][st]
                d.text((x,p+18+li*58),wd,font=ft,fill=col+(255,)); x+=ft.getlength(wd+' '); idx+=1
        r=pre(np.array(im)); s.cache[k]=r; return r
    def draw(s,cv,t):
        for i,(t0,t1,txt) in enumerate(s.segs):
            if t0-0.0<=t<=t1+0.15:
                words=txt.split(' '); n=len(words); tot=sum(len(w)+1 for w in words)
                a0=t0+0.1; a1=max(a0+.5,t1-0.25); acc=0; state=[]
                for w in words:
                    ws=a0+(a1-a0)*acc/tot; we=a0+(a1-a0)*(acc+len(w)+1)/tot; acc+=len(w)+1
                    state.append(0 if t>=we else (1 if t>=ws else 2))
                pm=s.bar(i,tuple(state)); a=clamp((t-t0)/.15)*(1-clamp((t-t1)/.15))
                dy=12*(1-eo(clamp((t-t0)/.2)))
                blit(cv,pm,540,s.y+pm.shape[0]/2+dy,a); return
class Scene:
    def __init__(s,D): s.D=D; s.els=[]; s.cap=None; s.sfx=[]
    def add(s,img,cx,cy,t0,t1=None,**kw):
        e=El(img,cx,cy,t0,t1,**kw); s.els.append(e); return e
    def frame(s,t):
        cv=PLATE.copy()
        for e in sorted(s.els,key=lambda e:e.z): e.draw(cv,t)
        if s.cap: s.cap.draw(cv,t)
        return cv
    def render(s,out,music,preview=None):
        n=int(round(s.D*FPS))
        if preview is not None:
            for t in preview: Image.fromarray(s.frame(t)).save(f'{out}_t{t}.png')
            return
        tmp=out+'.tmp.mp4'
        pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',music,'-map','0:v','-map','1:a','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',str(s.D),'-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        for i in range(n): pr.stdin.write(s.frame(i/FPS).tobytes())
        pr.stdin.close(); assert pr.wait()==0; os.replace(tmp,out)
# ---------- audio ----------
SR=48000
def sfx_wave(kind,dur=0.3):
    n=int(dur*SR); t=np.arange(n)/SR
    if kind=='pop': y=np.sin(2*np.pi*(520+900*np.exp(-t*40))*t)*np.exp(-t*22)
    elif kind=='whoosh':
        y=np.random.randn(n); k=np.ones(40)/40; y=np.convolve(y,k,'same')*np.sin(np.pi*np.minimum(1,t/dur))
    elif kind=='thud': y=np.sin(2*np.pi*(90*np.exp(-t*14)+45)*t)*np.exp(-t*12)
    elif kind=='ding': y=(np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1975*t))*np.exp(-t*6)
    elif kind=='tick': y=np.sin(2*np.pi*1800*t)*np.exp(-t*60)
    else: y=np.zeros(n)
    return y*0.6
def make_audio(music_wav,D,events,out):
    base=wave.open(music_wav); n=base.getnframes(); m=np.frombuffer(base.readframes(n),dtype='<i2').astype(np.float32)/32768
    N=int(D*SR); buf=np.zeros(N); L=min(N,len(m)); buf[:L]=m[:L]*0.55
    fade=int(1.2*SR); buf[-fade:]*=np.linspace(1,0,fade)
    for t,k in events:
        s=sfx_wave(k); i=int(t*SR)
        if i<N: j=min(N,i+len(s)); buf[i:j]+=s[:j-i]*0.5
    buf=np.clip(buf,-1,1); w=wave.open(out,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((buf*32767).astype('<i2').tobytes()); w.close()
