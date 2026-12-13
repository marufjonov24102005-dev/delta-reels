import sys,json,datetime; sys.path.insert(0,'/home/claude/vo/eng'); import specs
PH="📞 +998 90 833 83 33 · mathtest.uz"
def dt(day): return datetime.date(2026,12,2)+datetime.timedelta(days=day)
def stem(day,kind):
    D=dt(day).isoformat(); return f"{D}_{kind}{day}"
M=[]
def add(day,slot,kind,video,cover,cap):
    M.append(dict(date=dt(day).isoformat(),slot=slot,day=day,kind=kind,video=f"v/{video}",cover=f"v/{cover}",caption=cap,sheet_cell=("F" if slot=="08:00" else "I" if slot=="13:00" else "L")+str(day+5)))
# day 12 / 13 (voiced, existing files)
add(12,"08:00","ilbars","2026-12-02_ilbars12_45plus38_ak.mp4","2026-12-02_ilbars12_45plus38.jpg",f"Ilbarsning savoli! 🐆\n45 + 38 = ?  A) 73  B) 83\nKechagi javob: B — 14 (avval ko'paytirish).\nJavobni izohda yozing, ertaga to'g'risini aytaman 👇\n{PH}\n#matematika #ilbars #deltamatematika #bolalaruchun #mantiq")
add(12,"13:00","info","2026-12-02_info12_jadval_ak.mp4","2026-12-02_info12_jadval.jpg",f"Jadvalni yodlatmang! Buning o'rniga nima? 🔢\n1) Tushuning: 6 × 4 — to'rtta oltita. 2) Qism-qism: 6 × 4 = 6 × 2 + 6 × 2. 3) Takrorlang: kuniga 15 daqiqa, taymer bilan.\nFarzandingiz jadvalni qanday o'rganyapti? Izohda yozing 👇\n{PH}\n#deltamatematika #matematika #otaonalar #bolalaruchun #talim")
add(12,"18:00","layfxak","2026-12-02_layfxak12_9x47-ru_ovoz.mp4","2026-12-02_layfxak12_9x47-ru.jpg",f"9 × 47 = ? Без калькулятора, за 3 секунды! ⚡\n9 = 10 − 1: 47 × 10 = 470, минус 47 — 423.\nПопробуй: 9 × 38 = ? Ответ — в комментариях 👇\n{PH}\n#deltamatematika #layfxak #математика #лайфхак #дети")
add(13,"08:00","ilbars","2026-12-03_ilbars13_toq-son_ak.mp4","2026-12-03_ilbars13_toq-son.jpg",f"2, 4, 6, 9, 10: toq son qaysi? 🐆\nA) 6  B) 9\nKechagi javob: B — 83.\nJavobni izohda yozing, ertaga to'g'risini aytaman 👇\n{PH}\n#matematika #ilbars #deltamatematika #bolalaruchun #mantiq")
add(13,"13:00","info","2026-12-03_info13_yomon-koradi_ak.mp4","2026-12-03_info13_yomon-koradi.jpg",f"«Bolam matematikani yomon ko'radi». Sabab bolada emas 💛\n1) Misollar juda tez qiyinlashadi. 2) Xato qilsa, tanbeh eshitadi. 3) Davo — kichik qadamlar, oson misoldan.\nFarzandingiz qayerda to'xtadi? Izohda yozing 👇\n{PH}\n#deltamatematika #matematika #otaonalar #bolalaruchun #talim")
add(13,"18:00","layfxak","2026-12-03_layfxak13_85000-20foiz_ak.mp4","2026-12-03_layfxak13_85000-20foiz.jpg",f"85 000 so'mlik narsa, −20%. Narxi qancha? ⚡\n20% = 1/5. 85 000 ÷ 5 = 17 000, 85 000 − 17 000 = 68 000 so'm.\nSinab ko'ring: 60 000 so'm, −30% = ? Izohda yozing 👇\n{PH}\n#deltamatematika #layfxak #matematika #bolalaruchun #mantiq")
for d in range(14,31):
    s=specs.il_spec(d); st=stem(d,'ilbars')
    add(d,"08:00","ilbars",st+".mp4",st+".jpg",f"{s['hook']} 🐆\n{s['q']}  A) {s['A']}  B) {s['B']}\nKechagi javob: {s['yans']}.\nJavobni izohda yozing, ertaga to'g'risini aytaman 👇\n{PH}\n#matematika #ilbars #deltamatematika #bolalaruchun #mantiq")
    st=stem(d,'info'); add(d,"13:00","info",st+".mp4",st+".jpg",specs.INFO[d]['post'].replace('‘',"'").replace('’',"'")+f"\n{PH}\n#deltamatematika #matematika #otaonalar #bolalaruchun #talim")
    st=stem(d,'layfxak'); L=specs.LAY[d]; tags="#deltamatematika #layfxak #математика #лайфхак #дети" if L.get('lang')=='ru' else "#deltamatematika #layfxak #matematika #bolalaruchun #mantiq"
    add(d,"18:00","layfxak",st+".mp4",st+".jpg",L['post'].replace('‘',"'").replace('’',"'")+f"\n{PH}\n{tags}")
M.sort(key=lambda e:(e['date'],e['slot']))
json.dump(M,open('/home/claude/delta-reels/schedule.json','w'),ensure_ascii=False,indent=1)
print(len(M),M[0]['date'],M[-1]['date'])
import os
miss=[e for e in M if not os.path.exists('/home/claude/delta-reels/'+e['video']) or not os.path.exists('/home/claude/delta-reels/'+e['cover'])]
print('missing',[(e['date'],e['slot'],e['video']) for e in miss])
