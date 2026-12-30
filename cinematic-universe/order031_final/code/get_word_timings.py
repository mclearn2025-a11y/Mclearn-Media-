"""Step 1: word timings from the master recording (faster-whisper 'small', CPU, free).
Usage: python3 get_word_timings.py song.mp3 out_words.json [model_dir]"""
import sys,json,subprocess as sp,numpy as np
from faster_whisper import WhisperModel
src,out=sys.argv[1],sys.argv[2];m=WhisperModel(sys.argv[3] if len(sys.argv)>3 else 'small',device='cpu',compute_type='int8')
a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
res={}
for key,vad in (('vad',True),('novad',False)):
    segs,_=m.transcribe(a,language='en',vad_filter=vad,word_timestamps=True,condition_on_previous_text=False,beam_size=5,no_speech_threshold=0.9,log_prob_threshold=-2.0)
    res[key]=[[w.word,round(w.start,2),round(w.end,2),round(w.probability,3)] for s in segs for w in s.words]
json.dump(res,open(out,'w'));print(out,{k:len(v) for k,v in res.items()})
