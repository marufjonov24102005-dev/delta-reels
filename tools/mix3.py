import subprocess, re, os, sys, itertools
src=open('/home/claude/vo/mix.py').read().split("V='/home/claude/delta-reels/v/'")[0]
exec(src)
def silences(f,d=0.22):
    out=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af',f'silencedetect=noise=-35dB:d={d}','-f','null','-'],capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]
    e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
    return list(zip(s,e[:len(s)]))
def segment(f,chars):
    D=dur(f); sil=[(a,b) for a,b in silences(f) if a>0.3 and b<D-0.15]
    n=len(chars); tot=sum(chars); best=None
    for comb in itertools.combinations(range(len(sil)),n-1):
        pts=[0.0]+[(sil[i][0]+sil[i][1])/2 for i in comb]+[D]
        sc=0
        for k in range(n):
            sc+=((pts[k+1]-pts[k])/D-chars[k]/tot)**2
        sc-=0.01*sum(sil[i][1]-sil[i][0] for i in comb)
        if best is None or sc<best[0]: best=(sc,pts,[sil[i] for i in comb])
    return best[1],best[2]
def go(name,chars,starts,video,outp,cap=1.25,slack=1.0,gap=0.15):
    f=f'ak/{name}.mp3'; pts,cuts=segment(f,chars)
    print(name,'D',round(dur(f),2),'cuts',[(round(a,2),round(b,2)) for a,b in cuts])
    Vd=dur(video); items=[]; prev=None; n=len(chars)
    for i in range(n):
        p,d0,_,_=prep(f,f'ak/{name}_{i}',pts[i],pts[i+1],None)
        st=starts[i] if prev is None else max(starts[i],prev+gap)
        end_lim=(starts[i+1]+slack) if i<n-1 else (Vd-0.3)
        t=min(cap,max(1.0,d0/max(0.5,end_lim-st)))
        if t>1.001:
            run(['ffmpeg','-y','-i',p,'-af',f'atempo={t:.3f}',f'ak/{name}_{i}_T.wav']); p=f'ak/{name}_{i}_T.wav'
        d=dur(p); items.append((p,st,d)); prev=st+d
        print(' ',i+1,'raw',round(d0,2),'t',round(t,2),'start',round(st,2),'end',round(st+d,2),'screen',starts[i])
    print(' last end',round(prev,2),'of',round(Vd,2))
    render(items,video,outp)
    return items
def render(items,video,outp):
    ins=['-i',video]; fc=[]; labs=[]
    for k,(f,start,d) in enumerate(items):
        ins+=['-i',f]; ms=int(start*1000)
        fc.append(f'[{k+1}:a]adelay={ms}|{ms},volume=1.0[v{k}]'); labs.append(f'[v{k}]')
    fc.append(''.join(labs)+f'amix=inputs={len(items)}:normalize=0:dropout_transition=0,loudnorm=I=-15:TP=-1.5:LRA=7,asplit=2[vo][vsc]')
    fc.append('[0:a][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350:makeup=1[bg]')
    fc.append('[bg]volume=0.85[bg2]')
    fc.append('[bg2][vo]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.95,apad[a]')
    cmd=['ffmpeg','-y']+ins+['-filter_complex',';'.join(fc),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(dur(video)),outp+'.tmp.mp4']
    run(cmd); os.rename(outp+'.tmp.mp4',outp); print('done',outp,round(dur(outp),2))
V='/home/claude/delta-reels/v/'
J={
 'I12':([46,65,32,19,50],[0.12,2.94,5.55,7.86,11.49],V+'2026-12-02_ilbars12_45plus38.mp4','out/ilbars12_ak.mp4'),
 'I13':([62,48,22,12,50],[0.12,2.94,5.55,7.86,11.49],V+'2026-12-03_ilbars13_toq-son_fix.mp4','out/ilbars13_ak.mp4'),
 'N12':([41,50,46,43,40,70],[0.12,3.64,7.76,11.88,16.0,19.12],V+'2026-12-02_info12_jadval.mp4','out/info12_ak.mp4'),
 'N13':([50,43,50,50,31,70],[0.12,3.64,7.76,11.88,16.0,19.12],V+'2026-12-03_info13_yomon-koradi.mp4','out/info13_ak.mp4'),
 'L13':([62,30,48,57,15],[0.12,3.45,6.45,9.85,13.45],V+'2026-12-03_layfxak13_85000-20foiz.mp4','out/layfxak13_ak.mp4'),
}
if __name__=='__main__':
    for k in sys.argv[1:]:
        c,s,v,o=J[k]; go(k,c,s,v,o)
