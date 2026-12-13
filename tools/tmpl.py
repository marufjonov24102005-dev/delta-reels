import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dl import *
PHONE='+998 90 833 83 33'
def wrap(s,w,size,maxw):
    ft=font(w,size); out=[]; cur=''
    for wd in s.split(' '):
        t=(cur+' '+wd).strip()
        if ft.getlength(t)>maxw and cur: out.append(cur); cur=wd
        else: cur=t
    out.append(cur); return '\n'.join(out)
def cta_card():
    card=rr(880,280,44,TEAL,shadow=18); p=(card.width-880)//2
    a=text_img(PHONE,'x',84,WHITE,track=-0.02,pad=0); b=text_img('mathtest.uz','x',50,(204,251,241),track=0,pad=0)
    card.alpha_composite(a,(p+(880-a.width)//2,p+55)); card.alpha_composite(b,(p+(880-b.width)//2,p+175)); return card
def card_img(title,desc,col):
    w,h=670,226; im=rr(w,h,30,WHITE,shadow=14); p=(im.width-w)//2
    d=ImageDraw.Draw(im); d.rounded_rectangle((p,p,p+16,p+h),30,fill=col+(255,)); d.rectangle((p+8,p,p+16,p+h),fill=WHITE)
    d.rectangle((p+12,p+4,p+22,p+h-4),fill=WHITE); d.rounded_rectangle((p,p+10,p+11,p+h-10),5,fill=col+(255,))
    t=text_img(title.upper(),'x',36,col,track=0,align='left',pad=0); im.alpha_composite(t,(p+44,p+22))
    dd=text_img(wrap(desc,'sb',34,w-90),'sb',34,(52,62,86),track=0,align='left',pad=0,lh=1.25); im.alpha_composite(dd,(p+44,p+22+t.height+12))
    return im
def info_scene(sp,D=23.5):
    S=Scene(D); T=[0.12,3.64,7.76,11.88,16.0,19.12]; ev=[]
    S.cap=Cap([(T[i],(T[i+1] if i<5 else D-0.6)-0.05,sp['caps'][i]) for i in range(6)])
    S.add(pill(sp.get('tag','OTA-ONALAR UCHUN'),TEAL,size=44),540,172,0.05,T[1]+0.0,enter='drop',dur=.35,exit='fade')
    S.add(pill(sp.get('tag','OTA-ONALAR UCHUN'),TEAL,size=44),540,172,T[1]+.02,T[5],enter='none',dur=.01) if False else None
    hk=fit_text(sp['hook'],'x',980,118,minsize=64,track=-0.025,lh=1.08,color=NAVY)
    S.add(hk,540,430,0.0,T[1]-0.05,enter='snap',dur=.4,exit='up',xdur=.3)
    S.add(sprite('think',700),540,1090,0.15,T[1]-0.05,enter='rise',dur=.5,exit='fade',bob=6)
    S.add(pill(sp.get('tag','OTA-ONALAR UCHUN'),TEAL,size=36,padx=34,pady=10),540,150,T[1],T[5]-0.1,enter='fade',dur=.3)
    ti=fit_text(sp['title'],'x',980,76,minsize=50,track=-0.02,color=TEAL)
    S.add(ti,540,300,T[1],T[4]-0.05,enter='rise',dur=.45,exit='fade')
    ys=[560,810,1060]
    for i,(a,b,c) in enumerate(sp['cards']):
        S.add(card_img(a,b,c),400,ys[i],T[i+1]+0.45 if i==0 else T[i+1]+0.1,T[4]-0.05,enter='left',dur=.5,exit='fade')
        ev.append((T[i+1]+0.1,'pop'))
    S.add(sprite('thumb',380),925,900,T[1]+0.3,T[4]-0.05,enter='right',dur=.5,exit='fade',bob=5)
    cl=fit_text(sp['closing'],'x',960,104,minsize=60,track=-0.02,color=NAVY)
    S.add(cl,540,640,T[4],T[5]-0.05,enter='stamp',dur=.5,exit='up')
    S.add(sprite('think',640),540,1180,T[4]+0.1,T[5]-0.05,enter='rise',dur=.5,exit='fade',bob=5)
    S.add(text_img('Delta matematika\n{g:A dan O gacha 26 daraja}','x',66,NAVY,track=-0.02,lh=1.2),540,310,T[5],None,enter='rise',dur=.45)
    S.add(cta_card(),540,720,T[5]+0.25,None,enter='pop',dur=.5)
    S.add(sprite('wave',520),540,1230,T[5]+0.4,None,enter='rise',dur=.5,bob=6)
    ev=[(0.1,'whoosh'),(T[1]-0.05,'whoosh'),(T[4],'thud'),(T[5],'ding')]+ev
    return S,ev
def lay_scene(sp,D=16.6):
    S=Scene(D); T=[0.12,3.45,6.45,9.85,13.45]; ev=[]
    S.cap=Cap([(T[i],(T[i+1] if i<4 else D-0.5)-0.05,sp['caps'][i]) for i in range(5)])
    S.add(pill(sp.get('tag','LAYFXAK'),ORANGE,size=46,bolt=True),540,180,0.05,T[4]-0.1,enter='drop',dur=.35)
    pb=fit_text(sp['problem'],'x',980,128,minsize=64,track=-0.03,color=NAVY)
    S.add(pb,540,400,0.0,T[4]-0.1,enter='snap',dur=.4,exit='fade')
    if sp.get('psub'): S.add(text_img(sp['psub'],'x',58,ORANGE,track=-0.01,pad=0),540,400+pb.height//2+44,0.25,T[4]-0.1,enter='rise',dur=.4,exit='fade')
    S.add(sprite('think',560),540,1010,0.15,T[1]-0.05,enter='rise',dur=.5,exit='fade',bob=6)
    ys=[620,820]
    for i,(m,sub) in enumerate(sp['steps']):
        im=fit_text(m,'x',980,88,minsize=52,track=-0.02,color=NAVY)
        S.add(im,540,ys[i],T[i+1],T[4]-0.1,enter='rise',dur=.45,exit='fade')
        if sub: S.add(text_img(sub,'sb',36,GREY,track=0,pad=0),540,ys[i]+int(im.height/2)+20,T[i+1]+.15,T[4]-0.1,enter='fade',dur=.4,exit='fade')
        ev.append((T[i+1],'pop'))
    r=fit_text(sp['result'][0],'x',980,128,minsize=70,track=-0.025,color=NAVY)
    S.add(r,540,1090,T[3],T[4]-0.1,enter='stamp',dur=.45,exit='fade'); ev.append((T[3]+.2,'ding'))
    if sp['result'][1]: S.add(text_img(sp['result'][1],'sb',40,GREY,track=0,pad=0),540,1090+int(r.height/2)+26,T[3]+.35,T[4]-0.1,enter='fade',dur=.4,exit='fade')
    S.add(text_img(sp['try'],'x',70,NAVY,track=-0.02,lh=1.18),540,330,T[4],None,enter='stamp',dur=.5)
    S.add(text_img('Javobni izohda yozing' if sp.get('lang')!='ru' else 'Ответ — в комментариях','sb',40,GREY,track=0,pad=0),540,520,T[4]+.4,None,enter='fade',dur=.4)
    S.add(cta_card(),540,800,T[4]+.2,None,enter='pop',dur=.5)
    S.add(sprite('wave',470),540,1230,T[4]+.4,None,enter='rise',dur=.5,bob=6)
    ev=[(0.1,'whoosh'),(T[4],'thud')]+ev
    return S,ev
def il_scene(sp,D=17.1):
    S=Scene(D); ty,tq,tab,tth,tcta=0.12,2.94,5.55,7.86,11.49; ev=[]
    S.cap=Cap([(ty,tq-.05,sp['caps'][0]),(tq,tab-.05,sp['caps'][1]),(tab,tth-.05,sp['caps'][2]),(tth,tcta-.05,sp['caps'][3]),(tcta,D-1.0,sp['caps'][4])])
    S.add(pill(f"ILBARS SAVOLI · {sp['day']}-KUN",PURPLE,size=44),540,172,0.05,None,enter='drop',dur=.35)
    S.add(pill('KECHAGI JAVOB',TEAL,size=54,padx=48,pady=16),540,478,ty,tq-.05,enter='pop',dur=.4,exit='up')
    yg=text_img(sp['yans'],'x',130,TEAL,track=-0.02); S.add(yg,540,638,ty+.35,tq-.05,enter='stamp',dur=.4,exit='up')
    S.add(text_img(sp['ynote'],'sb',46,GREY,track=0,pad=0),540,732,ty+.8,tq-.05,enter='fade',dur=.35,exit='up')
    S.add(sprite('thumb',430),540,1230,ty+.1,tq,enter='rise',dur=.5,exit='fade')
    S.add(pill(sp['hook'],RED,size=54,padx=42,pady=12),540,300,tq,None,enter='pop',dur=.4,rot=-2)
    q=fit_text(sp['q'],'x',980,170,minsize=70,track=-0.03,color=NAVY)
    S.add(q,540,500,tq,None,enter='snap',dur=.4)
    def abcard(L,txt,col):
        im=rr(450,300,44,col,shadow=18); p=(im.width-450)//2; d=ImageDraw.Draw(im)
        ov=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(ov).ellipse((p+34,p+30,p+126,p+122),fill=(255,255,255,70)); im=Image.alpha_composite(im,ov); l=text_img(L,'x',64,WHITE,track=0,pad=0); im.alpha_composite(l,(p+80-l.width//2,p+76-l.height//2))
        v=fit_text(txt,'x',400,110,minsize=48,track=-0.02,color=WHITE,pad=0); im.alpha_composite(v,(p+225-v.width//2,p+120+(150-v.height)//2)); return im
    S.add(abcard('A',sp['A'],TEAL),295,910,tab,None,enter='left',dur=.45)
    S.add(abcard('B',sp['B'],PURPLE),785,910,tab+.5,None,enter='right',dur=.45); ev+= [(tab,'pop'),(tab+.5,'pop')]
    S.add(sprite('thumb',400),540,1300,tq+.5,tab-.05,enter='rise',dur=.5,exit='fade',bob=5)
    S.add(sprite('think',400),840,1290,tth,tcta-.1,enter='rise',dur=.5,exit='fade',bob=5)
    for i,(n,c) in enumerate((('3',(249,115,22)),('2',(249,115,22)),('1',(220,38,38)))):
        ring=rr(290,290,145,WHITE,shadow=14,border=c,bw=22); p=(ring.width-290)//2
        nt=text_img(n,'x',170,NAVY,track=0,pad=0); ring.alpha_composite(nt,(p+145-nt.width//2,p+145-nt.height//2))
        t0=tth+0.2+i*0.72; S.add(ring,295,1300,t0,t0+0.72,enter='pop',dur=.25,exit='fade',xdur=.1); ev.append((t0,'tick'))
    S.add(pill(sp.get('cta','Izohda yozing: A yoki B?'),ORANGE,size=58,padx=52,pady=22),540,1240,tcta,None,enter='pop',dur=.45,rot=-2)
    S.add(sprite('wave',420),540,1520-60,tcta+.3,None,enter='rise',dur=.5,bob=5,z=-1) if False else None
    ev=[(ty,'whoosh'),(tq,'thud'),(tcta,'ding')]+ev
    return S,ev
BUILD={'info':(info_scene,'info',23.5),'lay':(lay_scene,'layfxak',16.6),'il':(il_scene,'ilbars',17.1)}
def build(kind,sp,out,preview=None):
    fn,mus,D=BUILD[kind]; S,ev=fn(sp,D)
    if preview is not None:
        S.render(out,None,preview=preview); return
    wav=out+'.aud.wav'; make_audio(f'{HERE}/assets/music_{mus}.wav',D,ev,wav); S.render(out,wav); os.remove(wav)
