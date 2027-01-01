"""Chapter One opening: remove the metallic high-frequency 'whistle' on speech bursts (Order 031; v2 Order 032-D).
v2 FIX: ffmpeg afftdn delays audio by 1200 samples (25 ms @48 kHz). v1 did not remove it, so the cleaned
dialogue was 25 ms late against the picture and flammed at the 15.7 s crossfade. v2 measures the delay and removes it.
v2 also refuses to overwrite and soft-limits instead of hard-clipping.
Measured from the real 24 s mix: the whistle is not a steady tone, it rides on sibilant/air bursts (4.5-11 kHz).
Method: dynamic high-band reduction on the dialogue region only (de-esser + adaptive denoise), crossfade back to the
untouched original where the music starts. Nothing re-voiced, no words changed, sample alignment kept.
Usage: python3 ch1_dewhistle.py mix.wav bed.wav out_prefix [--dialogue-end 15.70]"""
import argparse,json,subprocess as sp,numpy as np
ap=argparse.ArgumentParser();ap.add_argument('mix');ap.add_argument('bed');ap.add_argument('out');ap.add_argument('--dialogue-end',type=float,default=15.70)
a=ap.parse_args();SR=48000;de=a.dialogue_end
def load(p):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def save(x,p):sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s24le',p],input=x.astype(np.float32).tobytes(),check=True)
orig=load(a.mix)
chain="deesser=i=0.7:m=0.9:f=0.45:s=o,deesser=i=0.5:m=0.7:f=0.6:s=o,afftdn=nr=10:nf=-50:tn=1,highshelf=f=9000:g=-4"
proc=np.frombuffer(sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',chain,'-f','f32le','-'],input=orig.tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)
import os
for suf in ('_dialogue_dewhistled.wav','_with_bed_mix.wav','_report.json'):
    if os.path.exists(a.out+suf): raise SystemExit(f'REFUSED: {a.out+suf} exists')
# measure the filter delay on the mono sum and remove it (expected 1200 samples)
def lag(x,y):
    n=len(x);c=np.fft.irfft(np.fft.rfft(x,2*n)*np.conj(np.fft.rfft(y,2*n)));k=int(np.argmax(c));return k if k<n else k-2*n
d=-lag(orig.mean(1).astype(float),proc[:len(orig)].mean(1).astype(float))
if not 0<=d<=4800: raise SystemExit(f'unexpected filter delay {d} samples')
proc=np.concatenate([proc[d:],np.zeros((d,2),np.float32)])[:len(orig)]
# crossfade processed -> original over 120 ms ending at dialogue end (music untouched)
k=int(de*SR);fade=int(0.12*SR);w=np.ones(len(orig));w[k:]=0;w[k-fade:k]=np.linspace(1,0,fade)
clean=proc*w[:,None]+orig*(1-w[:,None])
save(clean,a.out+'_dialogue_dewhistled.wav')
# optional bed under the dialogue only, ducked by the dialogue
bed=load(a.bed);L=min(len(bed),k)
mix=clean.copy();env=np.convolve(np.abs(clean[:L].mean(1)),np.ones(2400)/2400,'same');duck=np.clip(1-6*env,0.35,1.0)
mix[:L]+=bed[:L]*duck[:,None]*0.8
pk=float(np.abs(mix).max())
if pk>0.89: mix*=0.89/pk  # whole-file gain trim, no clipping
save(mix,a.out+'_with_bed_mix.wav')
def band_db(x,lo,hi,t0,t1):
    s=x[int(t0*SR):int(t1*SR)].mean(1);X=np.abs(np.fft.rfft(s*np.hanning(len(s))))**2;f=np.fft.rfftfreq(len(s),1/SR)
    return 10*np.log10(X[(f>=lo)&(f<hi)].sum()+1e-20)
rep={'dialogue_region_s':[0,de],'chain':chain,
 'whistle_band_4500_11000Hz_change_dB':round(band_db(clean,4500,11000,0,de)-band_db(orig,4500,11000,0,de),1),
 'speech_band_300_3400Hz_change_dB':round(band_db(clean,300,3400,0,de)-band_db(orig,300,3400,0,de),1),
 'music_region_after_dialogue_change_dB':round(band_db(clean,40,16000,de+0.2,len(orig)/SR)-band_db(orig,40,16000,de+0.2,len(orig)/SR),2),
 'samples_in':len(orig),'samples_out':len(clean),'filter_delay_removed_samples':int(d)}
json.dump(rep,open(a.out+'_report.json','w'),indent=1);print(json.dumps(rep))
