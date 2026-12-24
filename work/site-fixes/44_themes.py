import json,sys
sys.path.insert(0,'scripts'); from build_library import VALID_THEMES
T='''exactly-as-you-are striving ashamed loved
all-i-got surrendered trusting
check-the-heart forgotten loved
either-way anxious afraid trusting
everything-to-me surrendered trusting loved
god-with-us afraid peaceful joyful
gods-got-me anxious discouraged trusting
in-his-love afraid loved
keep-going discouraged weary hopeful
lean afraid trusting
life-will-change restored hopeful
look-to-jesus anxious peaceful trusting
love-is-not-easy weary loved
need-time-alone weary resting peaceful
new-perspective discouraged weary hopeful
not-my-will afraid surrendered trusting
real-love loved grateful
set-free striving restored joyful
show-up discouraged weary called
unlovable ashamed guilty loved
walk-humbly proud surrendered restored
you-see-me ashamed restored loved'''
T={l.split()[0]:l.split()[1:] for l in T.split('\n')}; assert all(set(v)<=VALID_THEMES for v in T.values())
p='data/library/songs.json'; d=json.load(open(p)); n=0
for s in d['songs']:
    if s['slug'] in T and s['is_released']: assert not s['themes'] or s['themes']==T[s['slug']]; s['themes']=T[s['slug']]; n+=1
assert n==22,n; json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
