import sys,shutil,os,json; sys.path.insert(0,'/home/claude/vo/eng'); sys.argv=sys.argv
from mix3 import *
import voice,specs
ST={'il':[0.12,2.94,5.55,7.86,11.49],'lay':[0.12,3.45,6.45,9.85,13.45],'info':[0.12,3.64,7.76,11.88,16.0,19.12]}
import datetime
R='/home/claude/delta-reels/v/'
OVR=json.load(open('/home/claude/vo/eng/voice_ovr.json')) if os.path.exists('/home/claude/vo/eng/voice_ovr.json') else {}
def base(kind,d):
    D=(datetime.date(2026,12,2)+datetime.timedelta(days=d)).isoformat(); k={'il':'ilbars','info':'info','lay':'layfxak'}[kind]
    return f"{D}_{k}{d}"
def do(kind,d):
    key=f"{kind}{d}"; beats=OVR.get(key) or {'il':voice.il_script,'info':voice.info_script,'lay':lambda x:voice.LAYV[x]}[kind](d)
    shutil.copy(f'/mnt/user-data/uploads/Downloads/vo_delta/{key}.mp3',f'ak/{key}.mp3')
    chars=[len(b) for b in beats]; b=base(kind,d)
    go(key,chars,ST[kind],R+b+'.mp4',R+b+'_ak.mp4')
if __name__=='__main__':
    for a in sys.argv[1:]:
        kind=''.join(c for c in a if c.isalpha()); d=int(''.join(c for c in a if c.isdigit())); do(kind,d)
