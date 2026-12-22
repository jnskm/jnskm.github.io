import json,re,glob,os,yaml,collections
t=json.load(open('.music-tracker.json'));print('tracker keys',{k:(type(v).__name__) for k,v in t.items()})
ids=next(v for v in t.values() if isinstance(v,list));print(len(ids),len(set(ids)))
fs=sorted(f for f in glob.glob('_music/*'));print('all entries',len(fs),'excluded',[f for f in fs if not f.endswith('.md') or os.path.basename(f)[0]=='_'])
S=[f for f in fs if f.endswith('.md') and os.path.basename(f)[0]!='_'];print('songs',len(S))
allid={};fm={};noid=[]
for f in S:
    s=open(f).read();i=re.findall(r'(?:youtu\.be/|watch\?v=)([\w-]{11})',s)
    [allid.setdefault(x,[]).append(f) for x in set(i)]
    if not i:noid.append(f)
    fm[f]=yaml.safe_load(s.split('---')[1])
print('ids in files',len(allid),'no id',noid,'multi',{k:v for k,v in allid.items() if len(v)>1})
print('tracker-files',set(ids)-set(allid),'files-tracker',set(allid)-set(ids))
for k in ['(Add lyrics here)','(Add inspiration and background for this song)','(Add Bible verse here)','(Add streaming links here)']:
    print(k,sum(k in open(f).read() for f in S))
print('distinct (Add..',collections.Counter(x for f in S for x in set(re.findall(r'\(Add[^)]*\)',open(f).read()))))
print('any placeholder',sum('(Add ' in open(f).read() for f in S))
for k in ['amazon_music','apple_music','spotify','youtube_music','youtube']:print(k,'missing',sum(not fm[f].get(k) for f in S))
for f in sorted(S,key=lambda f:str(fm[f].get('date')))[-5:]:print(f,{k:v for k,v in fm[f].items() if k!='cover_image'})
print('Private/Deleted titles',[f for f in S if 'private' in str(fm[f].get('title')).lower() or 'deleted' in str(fm[f].get('title')).lower()])
