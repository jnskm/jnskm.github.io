import sys,json,time,os,warnings; warnings.filterwarnings('ignore')
import whisper
D=os.path.expanduser('~/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/'); O=sys.argv[1]
m=whisper.load_model('medium',device='cpu'); m.register_buffer('alignment_heads',m.alignment_heads.to_dense(),persistent=False); m=m.to('mps')
for a in sys.argv[2:]:
    slug,f=a.split('=',1); t=time.time(); au=whisper.load_audio(D+f); out=[]
    for i in range(0,max(1,len(au)//16000-5),12):
        mel=whisper.log_mel_spectrogram(whisper.pad_or_trim(au[i*16000:(i+18)*16000]),n_mels=m.dims.n_mels).to('mps')
        _,p=m.detect_language(mel); l='ko' if p.get('ko',0)>p.get('en',0) else 'en'
        r=whisper.decode(m,mel,whisper.DecodingOptions(language=l,without_timestamps=True,fp16=True))
        if r.compression_ratio<2.4: out.append([i,r.text.strip()])
    json.dump({'file':f,'language':'windows','segments':out},open(f'{O}/{slug}.json','w'),ensure_ascii=False); print(slug,len(out),round(time.time()-t),'s',flush=True)
