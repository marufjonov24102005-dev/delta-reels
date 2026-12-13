import re
T_=(15,118,110); O_=(234,88,12); P_=(124,58,237)
def flat(s): return re.sub(r'\{\w:([^}]*)\}',r'\1',s).replace('\n',' ')
# ---------------- ILBARS: day -> question ----------------
# (hook, q, A, B, correct, note_for_next_day)
IL={
14:("Qaysi kasr katta?","1/2 yoki 1/3","1/2","1/3","A","Mahraj kattalashsa, bo‘lak kichrayadi"),
15:("Keyingi son nechchi?","1, 4, 9, 16, ?","20","25","B","Kvadratlar: 1², 2², 3², 4², 5²"),
16:("5 ta daftar necha so‘m?","2 ta daftar — 6 000 so‘m","15 000","12 000","A","Bittasi 3 000: 5 × 3 000"),
17:("Qaysi son katta?","0,5 yoki 0,25","0,25","0,5","B","0,5 = 0,50, bu 0,25 dan katta"),
18:("7 × 8 = ? 3 soniya!","7 × 8 = ?","54","56","B","Eslab qoling: 5, 6, 7, 8 → 56 = 7 × 8"),
19:("5° isisa, necha bo‘ladi?","−3° + 5° = ?","2°","−8°","A","Termometr 5 bo‘lak yuqoriga: −3 dan 2 gacha"),
20:("2,5 soat necha daqiqa?","2,5 soat = ? daqiqa","250","150","B","2 soat = 120, yarim soat = 30"),
21:("Soat nechchi bo‘ladi?","3:50 + 20 daqiqa","4:10","3:70","A","60 daqiqa = 1 soat"),
22:("10% chegirma — necha so‘m?","200 so‘mning 10% i","20","2","A","10% — o‘ndan bir: 200 ÷ 10"),
23:("Perimetr nechchi?","To‘g‘ri to‘rtburchak 5 × 3","15","16","B","P = 2 × (5 + 3). 15 — bu yuza"),
24:("Eng kichik tub son qaysi?","1 yoki 2","2","1","A","1 tub emas, 2 — eng kichik tub son"),
25:("x nechchi?","x + 7 = 15","8","22","A","x = 15 − 7 = 8"),
26:("Nechtasi 31 kunlik?","Yilda 12 oy","6","7","B","Yanvar, mart, may, iyul, avgust, oktabr, dekabr"),
27:("0,1 + 0,2 = ? Tuzoq!","0,1 + 0,2 = ?","0,03","0,3","B","1 o‘ndan + 2 o‘ndan = 3 o‘ndan"),
28:("Qaysi biri to‘g‘ri?","Uchburchak burchaklari yig‘indisi","180°","360°","A","Har qanday uchburchakda 180°"),
29:("Ko‘pchilik adashadi!","0 juft sonmi?","Yo‘q","Ha","B","0 ÷ 2 = 0, qoldiq yo‘q"),
30:("2027 yil necha kunlik?","2027 yilda necha kun","366","365","B","2027 kabisa emas: 365 kun"),
}
IL13=('B = 9','Qolganlari juft')
def il_spec(day):
    hook,q,A,B,c,note=IL[day]
    if day==14: yans,ynote=IL13
    else:
        ph,pq,pA,pB,pc,pn=IL[day-1]; yans=f"{pc} = {pA if pc=='A' else pB}"; ynote=pn
    caps=[f"Kecha javob: {yans}. {ynote}.",f"{hook} {q}",f"A — {A}.  B — {B}.","Qaysi biri? Uch soniya!","Javobni izohda yozing. Ertaga to‘g‘risini aytaman!"]
    return dict(day=day,yans=yans,ynote=ynote,hook=hook,q=q,A=A,B=B,caps=caps,ans=(c,note))
# ---------------- INFO ----------------
CTA_CAP="Delta matematika. Bog‘lanish: +998 90 833 83 33"
INFO={
14:dict(hook="Kasrni qisqartirishdan\noldin nima o‘rganiladi?",title="Avval — bo‘luvchilar",cards=[("1. Bo‘luvchi","12 ni qoldiqsiz bo‘ladigan sonlar: 1, 2, 3, 4, 6, 12.",T_),("2. EKUB","Ikki sonning eng katta umumiy bo‘luvchisi. 12 va 18 uchun — 6.",O_),("3. Keyin kasr","12/18 da surat va mahrajni 6 ga bo‘lamiz: 2/3. Bir qadamda!",P_)],closing="Farzandingiz kasrni\nqisqarta oladimi?",
  post="Kasrni qisqartirishdan oldin nima o‘rganiladi? 🤔\nAvval bo‘luvchilar va EKUB. Shunda 12/18 ni bir qadamda 2/3 ga qisqartirish mumkin. Delta’ning D darajasi shu bilan boshlanadi.\nFarzandingiz kasrni qisqarta oladimi? Izohda yozing 👇"),
15:dict(hook="Nega har varaqqa\ntaymer qo‘yamiz?",title="Taymer — bosim emas",cards=[("1. O‘sishni ko‘rasiz","Bugun 12 daqiqa, ikki haftadan keyin 8. Bola o‘z o‘sishini o‘zi ko‘radi.",T_),("2. Avval aniqlik","Vaqt xatosiz bajargandan keyin hisoblanadi. Shoshilish emas, ravonlik.",O_),("3. Boshqa bola bilan emas","Kechagi o‘z natijasi bilan solishtiramiz. Raqobat emas, o‘sish.",P_)],closing="Bolangiz kecha qancha\nvaqt sarflagan edi?",
  post="Nega har varaqqa taymer qo‘yamiz? ⏱\nTaymer bolani quvlash uchun emas: u o‘sishni ko‘rsatadi. Bugun 12 daqiqa, ikki haftadan keyin 8.\nFarzandingiz bir varaqqa necha daqiqa sarflaydi? Izohda yozing 👇"),
16:dict(hook="Farzandingiz aslida\nqaysi darajada?",title="Sinf — daraja emas",cards=[("1. Sinf ≠ daraja","5-sinf o‘quvchisi 3-sinf mavzusida qoqilishi mumkin. Sinfga qarab bilib bo‘lmaydi.",T_),("2. Qoqilgan joyni topamiz","Oson misollardan boshlab, bola qiynalgan joyni aniqlaymiz.",O_),("3. Aynan shu yerdan","Bola o‘z darajasidan boshlaydi: sakrash ham, ortda qolish ham yo‘q.",P_)],closing="Darajani aniqlash\nuchun bizga yozing",
  post="Farzandingiz aslida qaysi darajada? 🪜\nSinfga qarab bilib bo‘lmaydi: 5-sinf o‘quvchisi 3-sinf mavzusida qoqilishi mumkin. Biz qiynalgan joyni topib, aynan o‘sha yerdan boshlaymiz.\nDarajani aniqlash uchun direktga yozing 👇"),
17:dict(hook="Kasrlarda bola\nqayerda qoqiladi?",title="Eng ko‘p — uch joyda",cards=[("1. Qo‘shish","1/2 + 1/3 ni 2/5 deb yozadi: surat va mahrajni qo‘shadi. To‘g‘risi — 5/6.",O_),("2. Taqqoslash","«3 katta, demak 1/3 katta». Aslida 1/2 katta: mahraj kichik — bo‘lak katta.",T_),("3. Qisqartirish","Bo‘luvchilarni bilmasa, qisqartira olmaydi. Shuning uchun EKUB — D darajada.",P_)],closing="Farzandingiz qaysi\nbirida adashadi?",
  post="Kasrlarda bola aynan qayerda qoqiladi? 🍕\n1) qo‘shishda (1/2 + 1/3 ≠ 2/5), 2) taqqoslashda, 3) qisqartirishda. Delta’ning E darajasi shularni rasm va kichik qadamlar bilan o‘rgatadi.\nFarzandingiz qaysi birida adashadi? Izohda yozing 👇"),
18:dict(hook="Uy vazifasini bola\nuchun bajarmang!",title="Buning o‘rniga",cards=[("1. Yonida o‘tiring","Javobni aytmang. Faqat savol bering: «Nimani topish kerak?»",T_),("2. Xatoni o‘zi topsin","Delta’da xato faqat belgilanadi. Bola o‘zi topadi va tuzatadi.",O_),("3. Urinishni maqtang","«To‘g‘ri!» emas, «Sinab ko‘rding!» deng. Xatodan qo‘rqmaslik shunday paydo bo‘ladi.",P_)],closing="Bugun javobni\nayttingizmi?",
  post="Uy vazifasini bola uchun bajarmang! ✋\nBuning o‘rniga: yoningizda o‘tiring, savol bering, xatoni bola o‘zi topsin. O‘zi topgan xato esda qoladi.\nBugun javobni aytib yubordingizmi? Halol yozing 👇"),
19:dict(hook="−3 ga 5 qo‘shsak\nnecha bo‘ladi?",title="Javob: 2",cards=[("1. Termometr","Havo −3° edi, 5° isidi. Simob 5 bo‘lak yuqoriga ko‘tariladi: 2°.",T_),("2. Son o‘qi","Nol — o‘rtada. Chapda minus, o‘ngda plyus. Qo‘shish — o‘ngga yurish.",O_),("3. G darajada","Manfiy sonlar avval rasm bilan, keyin qoida bilan o‘rgatiladi.",P_)],closing="Farzandingiz buni\nhal qiladimi?",
  post="−3 ga 5 qo‘shsak necha bo‘ladi? 🌡\nTermometr yordam beradi: −3° dan 5° isisa — 2°. Delta’ning G darajasida manfiy sonlar rasm va son o‘qi bilan o‘rgatiladi.\nFarzandingiz hal qiladimi? Izohda yozing 👇"),
20:dict(hook="Bola 5 baho oldi.\nTushundimi?",title="Baho — natija",cards=[("1. Baho — belgi","5 — bugungi javob uchun belgi. U tushunganini kafolatlamaydi.",T_),("2. Tushuntirtiring","«Buni menga o‘rgat». Aytib bera olsa — tushungan.",O_),("3. Sonlarni almashtiring","Misol shartini o‘zgartiring. Yecha olsa — o‘zlashtirgan, yodlamagan.",P_)],closing="Oxirgi marta bola sizga\nbir narsani o‘rgatdimi?",
  post="Bola 5 baho oldi. Tushundimi? 🧠\nBaho — natija, tushunish — jarayon. Tekshirishning oson yo‘li: bolaga «Buni menga o‘rgat» deng va sonlarni almashtirib ko‘ring.\nSiz qanday tekshirasiz? Izohda yozing 👇"),
21:dict(hook="Nega har mavzu\nikki sahifa?",title="Avval tushun, keyin bajar",cards=[("1. «Tushun» sahifasi","Rasm va qisqa izoh: mavzu nima ekani ko‘rsatiladi.",T_),("2. «Bajar» sahifasi","Misollar bittadan oshib boradi. Bola o‘zi bajaradi.",O_),("3. Natija","Tushunmay bajarilgan misol — yodlash. Tushunib bajarilgan — bilim.",P_)],closing="Farzandingiz mavzuni\no‘zi tushunadimi?",
  post="Nega har mavzu ikki sahifadan iborat? 📖\nAvval «Tushun»: rasm va qisqa izoh. Keyin «Bajar»: misollar bittadan oshib boradi. Bola mavzuni o‘zi tushunib bajaradi.\nFarzandingiz mavzuni o‘zi tushunadimi? Izohda yozing 👇"),
22:dict(hook="Narx, masofa, vazn —\nhammasi o‘nli kasr!",title="O‘nli kasr hamma yerda",cards=[("1. Do‘konda","2,5 kg olma, 1,5 litr sut: tarozida o‘nli kasr.",T_),("2. Yo‘lda","3,5 km — uch yarim kilometr. Xarita, spidometr, jadval.",O_),("3. F darajada","O‘nli kasrni o‘qish, solishtirish, qo‘shish: rasm va kichik qadamlar bilan.",P_)],closing="Bola 0,5 va 0,25 ni\nsolishtira oladimi?",
  post="Narx, masofa, vazn — hammasi o‘nli kasr! ⚖️\n2,5 kg olma, 3,5 km yo‘l. Delta’ning F darajasi o‘nli kasrlarni rasm va kichik qadamlar bilan o‘rgatadi.\n0,5 va 0,25: qaysi biri katta? Izohda yozing 👇"),
23:dict(hook="Misolni yecha oladi,\nmasalani yecha olmaydi",title="Muammo — o‘qishda",cards=[("1. Ikki marta o‘qing","Birinchisi — hikoya, ikkinchisi — sonlar. Ovoz chiqarib o‘qish yordam beradi.",T_),("2. Berilgan va so‘ralgan","Nima ma’lum? Nimani topish kerak? Ikkalasini alohida yozing.",O_),("3. Rasm chizing","Chizma masalani ko‘rinadigan qiladi. Keyin amalni tanlash oson.",P_)],closing="Bugun masalani\nkim yechdi?",
  post="Misolni yecha oladi, masalani yecha olmaydi. Nega? 🧩\nKo‘pincha muammo hisoblashda emas, shartni o‘qishda. 3 qadam: ikki marta o‘qing, berilgan va so‘ralganni yozing, rasm chizing.\nBolangiz masalada nimada qoqiladi? Izohda yozing 👇"),
24:dict(hook="Keyingi darajaga\nqachon o‘tiladi?",title="Vaqt bilan emas",cards=[("1. Xatosiz bajaradi","Mavzu misollari xatosiz chiqadi.",T_),("2. O‘zi tushuntiradi","Nega shunday ekanini o‘z so‘zlari bilan aytib beradi.",O_),("3. Ravon bajaradi","Taymer ko‘rsatgan tinch tezlikda yechadi.",P_)],closing="Farzandingiz qaysi\nbosqichda turibdi?",
  post="Keyingi darajaga qachon o‘tiladi? 🚪\nTaqvimga qarab emas, o‘zlashtirishga qarab: xatosiz bajaradi, o‘zi tushuntiradi, ravon yechadi.\nFarzandingiz qaysi bosqichda? Izohda yozing 👇"),
25:dict(hook="x + 7 = 15\nBola nega qo‘rqadi?",title="Chunki x — noma’lum",cards=[("1. x — yashirin son","U shunchaki yashirin son. Uni topish topishmoq yechishga o‘xshaydi.",T_),("2. Tarozi","Ikki pallada teng yuk. Ikki tomondan 7 ni olsak, tarozi muvozanatda qoladi.",O_),("3. Tekshirib ko‘ring","x = 8. Joyiga qo‘yamiz: 8 + 7 = 15. To‘g‘ri!",P_)],closing="Bola x ni yashirin\nson deb biladimi?",
  post="x + 7 = 15. Bola nega qo‘rqadi? 🔍\nChunki x unga noma’lum va qo‘rqinchli tuyuladi. Aslida x — yashirin son. Tarozi misoli tenglamani tushunarli qiladi. Delta’ning H darajasida shunday boshlanadi.\nx nechchi? Izohda yozing 👇"),
26:dict(hook="15 daqiqa telefonsiz.\nNima o‘zgaradi?",title="Diqqat qaytadi",cards=[("1. Telefon — boshqa xonada","Ko‘rinib turgan telefon ham diqqatni tortadi.",T_),("2. Faqat 15 daqiqa","Kuniga 15 daqiqa, lekin to‘liq diqqat bilan.",O_),("3. Keyin — dam olish","Tugagach, bolaga o‘yin yoki multfilm vaqti bering.",P_)],closing="Bugun 15 daqiqa\ntelefonsiz bo‘ladimi?",
  post="15 daqiqa telefonsiz. Nima o‘zgaradi? 📵\nTelefonni boshqa xonaga qo‘ying, 15 daqiqa to‘liq diqqat bilan shug‘ullaning, keyin dam olish. Kam, lekin har kuni.\nBugun sinab ko‘rasizmi? Izohda yozing 👇"),
27:dict(hook="3 + 1 dan\noliy matematikagacha",title="15 kitob — bitta zina",cards=[("1. A — birinchi qadam","A kitobi 30 ichida qo‘shish va ayirishdan boshlanadi.",T_),("2. Sakrash yo‘q","Har daraja oldingisiga tayanadi: yangi mavzu avvalgisining davomi.",O_),("3. A dan O gacha","15 ta kitob tayyor. Dastur 26 darajagacha davom etadi.",P_)],closing="Farzandingiz zinaning\nqaysi pog‘onasida?",
  post="3 + 1 dan oliy matematikagacha: yo‘l qanday? 🪜\nDelta — 26 darajali dastur. A dan O gacha 15 ta kitob tayyor, har biri oldingisiga tayanadi: sakrash yo‘q.\nFarzandingiz zinaning qaysi pog‘onasida? Izohda yozing 👇"),
28:dict(hook="Baho tushdi.\nBirinchi nima qilasiz?",title="Koyimang — aniqlang",cards=[("1. Koyimang","Baho — natija, sabab emas. Avval bola bilan tinch gaplashing.",T_),("2. Qaysi mavzu?","Baho qaysi mavzudan tushdi? Daftardagi xatolarni birga ko‘ring.",O_),("3. Kichik qadamdan","O‘sha mavzuning oson misollaridan boshlang. Kuniga 15 daqiqa.",P_)],closing="Bahosi qaysi mavzudan\ntushgan edi?",
  post="Maktabda baho tushdi. Birinchi nima qilasiz? 📉\n1) Koyimang, 2) qaysi mavzuligini toping, 3) oson misollardan, kichik qadamlar bilan boshlang.\nSiz birinchi nima qilgansiz? Izohda yozing 👇"),
29:dict(hook="Ta’tilda matematika\nnega unutiladi?",title="Takror yo‘q — unutiladi",cards=[("1. Uzilish","Haftalab mashq qilinmasa, o‘rganilgan narsa xiralashadi.",T_),("2. Kuniga 15 daqiqa","Kam, lekin har kuni. Ta’tilda ham shu rejim.",O_),("3. O‘yin bilan","Do‘kon, narx, o‘yin: kundalik hayotda hisoblab ko‘ring.",P_)],closing="Ta’tilda matematika\nrejangiz bormi?",
  post="Ta’tilda matematika nega unutiladi? ❄️\nTakror bo‘lmasa, bilim xiralashadi. Yechim: kuniga 15 daqiqa va kundalik hayotdagi o‘yin: do‘kon, narx, hisob.\nTa’tilda rejangiz bormi? Izohda yozing 👇"),
30:dict(hook="Ota-onalar eng ko‘p\nso‘raydigan 3 savol",title="Qisqa javoblar",cards=[("«Kuniga qancha vaqt?»","15 daqiqa yetadi, lekin har kuni.",T_),("«Qaysi daraja?»","Sinfga qarab emas, bilimga qarab. Aniqlash uchun bizga yozing.",O_),("«Kitoblar tayyormi?»","Ha: A dan O gacha 15 daraja tayyor.",P_)],closing="Sizning savolingiz\nqanday?",
  post="Ota-onalar eng ko‘p so‘raydigan 3 savol 💬\n1) Kuniga qancha vaqt? — 15 daqiqa, har kuni. 2) Qaysi daraja? — bilimga qarab. 3) Kitoblar tayyormi? — A dan O gacha ha.\nSavolingiz bormi? Izohda yozing, javob beraman 👇"),
}
def info_spec(day):
    d=dict(INFO[day]); c=d['cards']
    d['caps']=[flat(d['hook']),f"{d['title']}. {c[0][1]}",c[1][1],c[2][1],flat(d['closing']),CTA_CAP]
    return d
# ---------------- LAYFXAK ----------------
LAY={
14:dict(problem="64 × 50 = ?",psub="2 soniyada!",steps=[("50 = {o:100 ÷ 2}","ellik — yuzning yarmi"),("64 × 100 = {o:6 400}","avval yuzga ko‘paytiramiz")],result=("{g:3 200}","6 400 ÷ 2 — yarmi"),try_="Sinab ko‘ring:\n48 × 50 = ?",tryans="2 400",
   post="64 × 50 = ? 2 soniyada! ⚡\n50 = 100 ÷ 2. Avval 64 × 100 = 6 400, keyin yarmi — 3 200.\nSinab ko‘ring: 48 × 50 = ? Javobni izohda yozing 👇"),
15:dict(lang='ru',tag='ЛАЙФХАК',problem="48 × 52 = ?",psub="Без калькулятора!",steps=[("48 = 50 {o:− 2},  52 = 50 {o:+ 2}","числа рядом с 50"),("50 × 50 − 2 × 2 = 2 500 − {o:4}","квадрат середины минус квадрат отступа")],result=("{g:2 496}","2 500 − 4"),try_="Попробуй:\n47 × 53 = ?",tryans="2 491",
   post="48 × 52 = ? Без калькулятора! ⚡\n48 = 50 − 2, 52 = 50 + 2. Тогда 2 500 − 4 = 2 496.\nПопробуй: 47 × 53 = ? Ответ — в комментариях 👇"),
16:dict(problem="4 152 — 3 ga bo‘linadimi?",psub="Bo‘lmasdan bilamiz!",steps=[("4 + 1 + 5 + 2 = {o:12}","raqamlar yig‘indisi"),("12 ÷ 3 = 4 — {o:bo‘linadi}","yig‘indi 3 ga bo‘linsa, son ham bo‘linadi")],result=("{g:Ha, bo‘linadi!}","4 152 ÷ 3 = 1 384"),try_="Sinab ko‘ring:\n7 138 — 3 ga bo‘linadimi?",tryans="yo‘q",
   post="4 152 — 3 ga bo‘linadimi? Bo‘lmasdan bilamiz! ⚡\nRaqamlar yig‘indisi: 4 + 1 + 5 + 2 = 12, 12 esa 3 ga bo‘linadi. Demak, son ham bo‘linadi.\nSinab ko‘ring: 7 138. Izohda yozing 👇"),
17:dict(problem="3 716 — 4 ga bo‘linadimi?",psub="Bo‘lmasdan bilamiz!",steps=[("Oxirgi ikki raqam: {o:16}","faqat oxirgisiga qaraymiz"),("16 ÷ 4 = 4 — {o:bo‘linadi}","oxirgi ikki raqam 4 ga bo‘linsa, butun son ham")],result=("{g:Ha, bo‘linadi!}","3 716 ÷ 4 = 929"),try_="Sinab ko‘ring:\n5 238 — 4 ga bo‘linadimi?",tryans="yo‘q",
   post="3 716 — 4 ga bo‘linadimi? ⚡\nFaqat oxirgi ikki raqamga qarang: 16 ÷ 4 = 4. Bo‘linadi!\nSinab ko‘ring: 5 238. Izohda yozing 👇"),
18:dict(lang='ru',tag='ЛАЙФХАК',problem="11 × 76 = ?",psub="За 3 секунды!",steps=[("7 {o:_} 6  —  раздвигаем","между цифрами будет сумма"),("7 + 6 = {o:13}  → 1 к семёрке","7 + 1 = 8, пишем 3")],result=("{g:836}","8 · 3 · 6"),try_="Попробуй:\n11 × 58 = ?",tryans="638",
   post="11 × 76 = ? За 3 секунды! ⚡\nРаздвигаем 7 и 6, ставим между ними сумму: 7 + 6 = 13. Единицу прибавляем к 7 → 836.\nПопробуй: 11 × 58 = ? Ответ — в комментариях 👇"),
19:dict(problem="98 + 67 = ?",psub="2 soniyada!",steps=[("98 + {o:2} = 100","2 ni 67 dan olamiz"),("67 − 2 = 65  →  100 + {o:65}","qolganini qo‘shamiz")],result=("{g:165}","100 + 65"),try_="Sinab ko‘ring:\n97 + 58 = ?",tryans="155",
   post="98 + 67 = ? 2 soniyada! ⚡\n98 ga 2 qo‘shsak — 100. 2 ni 67 dan olamiz: 100 + 65 = 165.\nSinab ko‘ring: 97 + 58 = ? Izohda yozing 👇"),
20:dict(lang='ru',tag='ЛАЙФХАК',problem="3/4 = ?%",psub="Сколько это процентов?",steps=[("100% ÷ 4 = {o:25%}","одна четвертая"),("25% × 3 = {o:75%}","три четвертых")],result=("{g:75%}","3/4 = 75/100"),try_="Попробуй:\n3/5 = ?%",tryans="60%",
   post="3/4 — сколько это процентов? ⚡\n100% ÷ 4 = 25%, а три четверти: 25% × 3 = 75%.\nПопробуй: 3/5 = ?% Ответ — в комментариях 👇"),
21:dict(problem="86 × 0,5 = ?",psub="2 soniyada!",steps=[("0,5 = {o:1/2}","yarim — yarmi"),("86 ÷ 2 = {o:43}","0,5 ga ko‘paytirish — yarmini olish")],result=("{g:43}","86 × 0,5 = 43"),try_="Sinab ko‘ring:\n68 × 0,5 = ?",tryans="34",
   post="86 × 0,5 = ? 2 soniyada! ⚡\n0,5 — bu yarim. 0,5 ga ko‘paytirish — yarmini olish: 86 ÷ 2 = 43.\nSinab ko‘ring: 68 × 0,5 = ? Izohda yozing 👇"),
22:dict(lang='ru',tag='ЛАЙФХАК',problem="13² = ?",psub="За 2 секунды!",steps=[("13 + 3 = 16  →  16 × 10 = {o:160}","прибавь 3, умножь на 10"),("3² = {o:9}  →  160 + 9","квадрат добавки")],result=("{g:169}","160 + 9"),try_="Попробуй:\n14² = ?",tryans="196",
   post="13² = ? За 2 секунды! ⚡\n13 + 3 = 16, 16 × 10 = 160, плюс 3² = 9 → 169.\nПопробуй: 14² = ? Ответ — в комментариях 👇"),
23:dict(problem="503 − 168 = ?",psub="Ustunsiz, 3 soniyada!",steps=[("503 − {o:200} = 303","avval 200 ni ayiramiz"),("168 = 200 − {o:32}  →  303 + 32","ortiqcha 32 ni qaytaramiz")],result=("{g:335}","303 + 32"),try_="Sinab ko‘ring:\n702 − 456 = ?",tryans="246",
   post="503 − 168 = ? Ustunsiz, 3 soniyada! ⚡\nAvval 200 ni ayiramiz: 303. 168 = 200 − 32, ortiqcha 32 ni qaytaramiz: 335.\nSinab ko‘ring: 702 − 456 = ? Izohda yozing 👇"),
24:dict(problem="18/24 = ?",psub="Bir qadamda qisqartiring!",steps=[("18 va 24: umumiy bo‘luvchi {o:6}","EKUB — 6"),("18 ÷ 6 = 3,   24 ÷ 6 = {o:4}","ikkalasini 6 ga bo‘lamiz")],result=("{g:3/4}","18/24 = 3/4"),try_="Sinab ko‘ring:\n24/36 = ?",tryans="2/3",
   post="18/24 ni bir qadamda qisqartiring! ⚡\n18 va 24 ning eng katta umumiy bo‘luvchisi — 6. Ikkalasini 6 ga bo‘lamiz: 3/4.\nSinab ko‘ring: 24/36 = ? Izohda yozing 👇"),
25:dict(lang='ru',tag='ЛАЙФХАК',problem="(−3) × (−4) = ?",psub="Почему плюс?",steps=[("3 × 4 = {o:12}","сначала числа без знаков"),("{r:−} × {r:−} = {o:+}","два минуса дают плюс")],result=("{g:+12}","(−3) × (−4) = 12"),try_="Попробуй:\n(−5) × (−6) = ?",tryans="30",
   post="(−3) × (−4) = ? Почему плюс? ⚡\nСначала 3 × 4 = 12. Два минуса дают плюс: +12.\nПопробуй: (−5) × (−6) = ? Ответ — в комментариях 👇"),
26:dict(problem="85 : 5 = ?",psub="2 soniyada!",steps=[("5 = {o:10 ÷ 2}","5 ga bo‘lish = ×2, keyin ÷10"),("85 × 2 = {o:170}","avval ikkilantiramiz")],result=("{g:17}","170 ÷ 10"),try_="Sinab ko‘ring:\n135 : 5 = ?",tryans="27",
   post="85 : 5 = ? 2 soniyada! ⚡\nAvval ikkilantiramiz: 85 × 2 = 170, keyin 10 ga bo‘lamiz: 17.\nSinab ko‘ring: 135 : 5 = ? Izohda yozing 👇"),
27:dict(problem="50 ning 8% i = ?",psub="3 soniyada!",steps=[("8% × 50  =  {o:50%} × 8","joylarini almashtiramiz"),("50% — yarmi:  8 ÷ 2 = {o:4}","50 foiz — yarmi")],result=("{g:4}","50 ning 8% i = 4"),try_="Sinab ko‘ring:\n50 ning 14% i = ?",tryans="7",
   post="50 ning 8% i = ? 3 soniyada! ⚡\nFoizda joylarni almashtirish mumkin: 8% × 50 = 50% × 8 = yarmi, ya’ni 4.\nSinab ko‘ring: 50 ning 14% i = ? Izohda yozing 👇"),
28:dict(lang='ru',tag='ЛАЙФХАК',problem="1 + 2 + … + 100 = ?",psub="За 5 секунд!",steps=[("1 + 100 = 101,  2 + 99 = 101 …","пары с одинаковой суммой"),("50 пар × 101 = {o:5 050}","всего пар — 50")],result=("{g:5 050}","50 × 101"),try_="Попробуй:\n1 + 2 + … + 10 = ?",tryans="55",
   post="1 + 2 + … + 100 = ? За 5 секунд! ⚡\nСтавим числа в пары: 1 + 100, 2 + 99 … Каждая пара даёт 101, пар — 50. Итого 5 050.\nПопробуй: 1 + 2 + … + 10 = ? Ответ — в комментариях 👇"),
29:dict(problem="14 × 16 = ?",psub="3 soniyada!",steps=[("14 + {o:6} = 20  →  20 × 10 = 200","birinchiga ikkinchining birligini qo‘shamiz"),("4 × 6 = {o:24}  →  200 + 24","birliklar ko‘paytmasini qo‘shamiz")],result=("{g:224}","200 + 24"),try_="Sinab ko‘ring:\n13 × 17 = ?",tryans="221",
   post="14 × 16 = ? 3 soniyada! ⚡\n14 + 6 = 20, 20 × 10 = 200. Keyin birliklar: 4 × 6 = 24. 200 + 24 = 224.\nSinab ko‘ring: 13 × 17 = ? Izohda yozing 👇"),
30:dict(problem="3 ta layfxak,\n1 ta video",psub="Saqlab qo‘ying!",steps=[("46 × 5 = 46 × 10 {o:÷ 2}","5 ga ko‘paytirish: ×10, keyin yarmi"),("47 + 99 = 47 + 100 {o:− 1}","99 ni qo‘shish: +100, keyin −1")],result=("{g:35² = 1225}","3 × 4 = 12, oxiriga 25"),try_="Sinab ko‘ring:\n84 × 5 = ?",tryans="420",
   post="Oyning 3 ta eng foydali layfxagi 🏆\n46 × 5 → ×10, keyin yarmi. 47 + 99 → +100, keyin −1. 35² → 3 × 4 = 12, oxiriga 25: 1225.\nSinab ko‘ring: 84 × 5 = ? Izohda yozing 👇"),
}
def lay_spec(day):
    d=dict(LAY[day]); ru=d.get('lang')=='ru'; st=d['steps']; r=d['result']
    cap0=flat(d['problem'])+(' — '+d['psub'] if d.get('psub') else '')
    d['try']=d.pop('try_')
    d['caps']=[cap0,f"{flat(st[0][0])}: {st[0][1]}",f"{flat(st[1][0])}: {st[1][1]}",(f"Ответ: {flat(r[0])}!" if ru else f"Javob: {flat(r[0])}!"),(flat(d['try'])+(' Сохрани!' if ru else ' Saqlab qo‘ying!'))]
    return d
