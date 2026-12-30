"""Turn alignment JSON into delivery captions. Usage: python3 finalize_captions.py
Rules: drop placements < 0.3 s (duplicates); conf < 0.45 -> listed as CHECK (shown, needs listening approval);
PROPOSED lines (acoustic + timing evidence, Ch4 2:10-2:40) go only in the _WITH_PROPOSED files."""
import json
OUT='/home/claude/o29/out/captions/'
PROPOSED={'ch4':[ (144.40,147.80,"Words don’t weigh what actions owe!","sound match 0.72/0.56 vs confirmed hook; phrase heard 144.4-147.8"),
                  (157.90,161.40,"Words don’t weigh what actions owe!","sound match 0.87 vs confirmed hook; phrase heard 157.9-161.4")]}
NAMES={'ch3':'MP_Ch3_I_Cant_Tell_OFFICIAL','ch4':'MP_Ch4_Words_Dont_Weigh_OFFICIAL'}
def ts(t,sep=','):
    ms=int(round(t*1000));return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d}{sep}{ms%1000:03d}"
def write(cues,path,offset=0.0):
    cues=sorted(cues,key=lambda c:c[0])
    srt=[];vtt=['WEBVTT','']
    for i,(s,e,t) in enumerate(cues):
        nxt=cues[i+1][0] if i+1<len(cues) else e+2
        e2=max(min(e+0.5,nxt-0.04),s+0.7)
        srt+= [str(i+1),f"{ts(s+offset)} --> {ts(e2+offset)}",t,'']
        vtt+= [f"{ts(s+offset,'.')} --> {ts(e2+offset,'.')}",t,'']
    open(path+'.srt','w',encoding='utf-8').write('\n'.join(srt));open(path+'.vtt','w',encoding='utf-8').write('\n'.join(vtt))
report={}
for ch in ('ch3','ch4'):
    d=json.load(open(f'{ch}_alignment.json'))
    placed=[r for r in d['lines'] if r['status']=='PLACED' and r['end']-r['start']>=0.3]
    unres=[r for r in d['lines'] if r['status']=='UNRESOLVED']
    cues=[(r['start'],r['end'],r['text'].replace('(Ad-lib: ','(')) for r in placed]
    write(cues,OUT+NAMES[ch]+'_song_clock')
    if ch=='ch3': write(cues,OUT+NAMES[ch]+'_film_clock_plus12s',12.0)   # ChatGPT 71-shot candidate: 12 s prelude
    if ch in PROPOSED:
        write(cues+[(a,b,t) for a,b,t,_ in PROPOSED[ch]],OUT+NAMES[ch]+'_WITH_PROPOSED_song_clock')
    report[ch]={'placed':len(placed),'performed_repeats':sum(1 for r in placed if r.get('repeat')),
        'check_low_confidence':[{'t':round(r['start'],2),'line':r['text'],'conf':r['conf']} for r in placed if r['conf']<0.45],
        'unresolved_not_shown':[{'section':r['sec'],'line':r['text']} for r in unres],
        'proposed_needs_listening':[{'start':a,'end':b,'line':t,'evidence':ev} for a,b,t,ev in PROPOSED.get(ch,[])],
        'performed_not_on_sheet':d['performed_not_on_sheet']}
json.dump(report,open(OUT+'caption_timing_report.json','w'),indent=1,ensure_ascii=False)
for ch,r in report.items():
    print(ch,'placed',r['placed'],'(repeats',r['performed_repeats'],') CHECK',len(r['check_low_confidence']),'UNRESOLVED',len(r['unresolved_not_shown']),'PROPOSED',len(r['proposed_needs_listening']))
    for c in r['check_low_confidence']: print('   CHECK',c)
