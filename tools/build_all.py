import sys,os,datetime; sys.path.insert(0,'/home/claude/vo/eng')
from tmpl import *; import specs
OUT='/home/claude/delta-reels/v/'
def dt(day): return datetime.date(2026,12,2)+datetime.timedelta(days=day)
def run(kind,days):
    for d in days:
        D=dt(d).isoformat(); 
        if kind=='il': sp=specs.il_spec(d); nm=f"{D}_ilbars{d}"; t=4.5
        elif kind=='info': sp=specs.info_spec(d); nm=f"{D}_info{d}"; t=2.2
        else: sp=specs.lay_spec(d); nm=f"{D}_layfxak{d}"; t=2.2
        out=OUT+nm+'.mp4'
        build(kind,sp,out)
        build(kind,sp,OUT+nm+'_c',preview=[t])
        Image.open(OUT+nm+f'_c_t{t}.png').convert('RGB').save(OUT+nm+'.jpg',quality=90); os.remove(OUT+nm+f'_c_t{t}.png')
        print('done',nm,flush=True)
if __name__=='__main__': run(sys.argv[1],[int(x) for x in sys.argv[2:]])
