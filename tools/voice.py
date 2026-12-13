import re,sys; sys.path.insert(0,'/home/claude/vo/eng'); import specs
U=['nol','bir','ikki','uch','to‘rt','besh','olti','yetti','sakkiz','to‘qqiz']
T=['','o‘n','yigirma','o‘ttiz','qirq','ellik','oltmish','yetmish','sakson','to‘qson']
def num(n):
    if n<10: return U[n]
    if n<100: return (T[n//10]+(' '+U[n%10] if n%10 else ''))
    if n<1000: return (U[n//100]+' yuz'+(' '+num(n%100) if n%100 else ''))
    if n<1000000: return ((num(n//1000)+' ' if n//1000!=1 else '')+'ming'+(' '+num(n%1000) if n%1000 else ''))
    return str(n)
def conv(s):
    s=s.replace('−','-').replace('‘',"'").replace('’',"'")
    s=re.sub(r'(\d)\s(\d{3})(?!\d)',r'\1\2',s)           # 6 000 -> 6000
    s=re.sub(r'(\d+)/(\d+)',lambda m:f"{num(int(m.group(2)))}dan {num(int(m.group(1)))}",s)
    s=re.sub(r'(\d+),(\d+)',lambda m:f"{num(int(m.group(1)))} butun {num(int(m.group(2)))}",s)
    s=re.sub(r'(\d+)%',lambda m:f"{num(int(m.group(1)))} foiz",s)
    s=re.sub(r'(\d+)°',lambda m:f"{num(int(m.group(1)))} daraja",s)
    s=re.sub(r'(\d+):(\d+)',lambda m:f"{num(int(m.group(1)))} {num(int(m.group(2)))}",s)
    s=s.replace('²',' kvadrat').replace(' × ',' ko‘paytuv ').replace(' ÷ ',' bo‘luv ').replace(' + ',' qo‘shuv ').replace(' - ',' ayiruv ').replace(' = ',' teng ').replace(' : ',' bo‘luv ')
    s=re.sub(r'(?<![\w])-(\d+)',lambda m:'minus '+m.group(1),s)
    s=re.sub(r'\d+',lambda m:num(int(m.group())),s)
    s=s.replace(' x ',' iks ').replace('x ','iks ').replace('—','').replace('…','')
    return re.sub(r'\s+',' ',s).strip()
def il_script(d):
    sp=specs.il_spec(d); c=sp['caps']
    beats=[f"Kecha javob {sp['yans'].replace('=','—')}. {sp['ynote']}.", f"{sp['hook']} {sp['q']}", f"A — {sp['A']}. B — {sp['B']}.", "Qaysi biri? Uch soniya!", "Javobni izohda yozing. Ertaga to‘g‘risini aytaman!"]
    return [conv(b) for b in beats]
def info_script(d):
    sp=specs.info_spec(d); c=sp['caps']
    b=[sp['hook'].replace('\n',' '), f"{sp['title']}. {sp['cards'][0][1]}", sp['cards'][1][1], sp['cards'][2][1], sp['closing'].replace('\n',' '), "Delta matematika. Bog‘lanish uchun raqam ekranda."]
    return [conv(x) for x in b]
# hand-written Uzbek layfxak speeches (spoken, natural)
LAYV={
14:["Oltmish to‘rt ko‘paytuv ellik. Ikki soniyada!","Ellik — bu yuzning yarmi.","Avval oltmish to‘rtni yuzga ko‘paytiramiz: olti ming to‘rt yuz.","Endi yarmini olamiz: uch ming ikki yuz!","Sinab ko‘ring: qirq sakkiz ko‘paytuv ellik. Saqlab qo‘ying!"],
16:["To‘rt ming bir yuz ellik ikki, uchga bo‘linadimi? Bo‘lmasdan bilamiz!","Raqamlar yig‘indisini topamiz: to‘rt, bir, besh, ikki — o‘n ikki.","O‘n ikki uchga bo‘linadi. Demak, son ham bo‘linadi.","Ha, bo‘linadi!","Sinab ko‘ring: yetti ming bir yuz o‘ttiz sakkiz. Saqlab qo‘ying!"],
17:["Uch ming yetti yuz o‘n olti, to‘rtga bo‘linadimi? Bo‘lmasdan bilamiz!","Faqat oxirgi ikki raqamga qaraymiz: o‘n olti.","O‘n olti to‘rtga bo‘linadi. Demak, butun son ham bo‘linadi.","Ha, bo‘linadi!","Sinab ko‘ring: besh ming ikki yuz o‘ttiz sakkiz. Saqlab qo‘ying!"],
19:["To‘qson sakkiz qo‘shuv oltmish yetti. Ikki soniyada!","To‘qson sakkizga ikkini qo‘shsak — yuz. Ikkini oltmish yetti dan olamiz.","Oltmish yetti ayiruv ikki — oltmish besh. Yuz qo‘shuv oltmish besh.","Yuz oltmish besh!","Sinab ko‘ring: to‘qson yetti qo‘shuv ellik sakkiz. Saqlab qo‘ying!"],
21:["Sakson olti ko‘paytuv nol butun besh. Ikki soniyada!","Nol butun besh — bu yarim.","Yarimga ko‘paytirish — yarmini olish: sakson olti ni ikkiga bo‘lamiz.","Qirq uch!","Sinab ko‘ring: oltmish sakkiz ko‘paytuv nol butun besh. Saqlab qo‘ying!"],
23:["Besh yuz uch ayiruv bir yuz oltmish sakkiz. Ustunsiz, uch soniyada!","Avval ikki yuzni ayiramiz: uch yuz uch.","Bir yuz oltmish sakkiz — bu ikki yuz ayiruv o‘ttiz ikki. Ortiqcha o‘ttiz ikkini qaytaramiz.","Uch yuz uch qo‘shuv o‘ttiz ikki — uch yuz o‘ttiz besh!","Sinab ko‘ring: yetti yuz ikki ayiruv to‘rt yuz ellik olti. Saqlab qo‘ying!"],
24:["O‘n sakkizdan yigirma to‘rtga. Bir qadamda qisqartiring!","O‘n sakkiz va yigirma to‘rtning umumiy bo‘luvchisi — olti.","Ikkalasini oltiga bo‘lamiz: uch va to‘rt.","Uchdan to‘rt!","Sinab ko‘ring: yigirma to‘rtdan o‘ttiz olti. Saqlab qo‘ying!"],
26:["Sakson besh ni beshga bo‘lamiz. Ikki soniyada!","Beshga bo‘lish — ikkiga ko‘paytirib, o‘nga bo‘lish.","Sakson besh ko‘paytuv ikki — bir yuz yetmish.","Bir yuz yetmishni o‘nga bo‘lamiz: o‘n yetti!","Sinab ko‘ring: bir yuz o‘ttiz besh ni beshga bo‘ling. Saqlab qo‘ying!"],
27:["Ellikning sakkiz foizi. Uch soniyada!","Foizda joylarni almashtirish mumkin: sakkiz foiz ellik — ellik foiz sakkiz.","Ellik foiz — bu yarmi. Sakkizning yarmi — to‘rt.","To‘rt!","Sinab ko‘ring: ellikning o‘n to‘rt foizi. Saqlab qo‘ying!"],
29:["O‘n to‘rt ko‘paytuv o‘n olti. Uch soniyada!","O‘n to‘rtga ikkinchi sonning birligini qo‘shamiz: oltita. Yigirma. Yigirma ko‘paytuv o‘n — ikki yuz.","Endi birliklarni ko‘paytiramiz: to‘rt ko‘paytuv olti — yigirma to‘rt.","Ikki yuz qo‘shuv yigirma to‘rt — ikki yuz yigirma to‘rt!","Sinab ko‘ring: o‘n uch ko‘paytuv o‘n yetti. Saqlab qo‘ying!"],
30:["Uchta layfxak, bitta video!","Qirq olti ko‘paytuv besh: avval o‘nga ko‘paytiring, keyin yarmini oling.","Qirq yetti qo‘shuv to‘qson to‘qqiz: yuz qo‘shing, bir ayiring.","O‘ttiz besh kvadrat: uch ko‘paytuv to‘rt — o‘n ikki. Oxiriga yigirma besh. Bir ming ikki yuz yigirma besh!","Sinab ko‘ring: sakson to‘rt ko‘paytuv besh. Saqlab qo‘ying!"],
}
def scripts():
    out=[]  # (date order key, id, kind, day, beats)
    for d in range(14,31):
        out.append((d,'il',il_script(d)))
        out.append((d,'info',info_script(d)))
        if d in LAYV: out.append((d,'lay',LAYV[d]))
    return out
if __name__=='__main__':
    tot=0
    for d,k,b in scripts():
        n=sum(len(x) for x in b)+len(b)-1; tot+=n; print(d,k,n)
        if d==14 or d in (30,): print('   ',b)
    print('total',tot)
