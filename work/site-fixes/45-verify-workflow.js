export const meta = {
  name: 'verify-lyrics',
  description: 'Six reviewers compare the lyrics on 66 song pages with audio transcripts and slide images',
  phases: [{ title: 'Verify' }],
}
const G = [["99-and-one","be-still","be-still-rmx20250501","beloved","beyond","blessed","breathe-my-soul","cant-feel","center","choice","christ-in-me"],["closer","come-and-rest","dance","dance-sing-celebrate","done","eternal","everything-to-me","faithful-and-true","fear-not","follow-me","forever"],["forgiven","full-of-mercy","go-to-him","gold-in-the-fire","golden","guide-me","he-knows-your-name","he-will-provide","home","joy","king-of-kings"],["light","more-of-you","more-than-sparrows","my-shepherd","my-shepherd-rmx-ko-20250414","never-alone","never-changes","never-let-go","new-perspective","one-more-step","only-jesus"],["peace","perfect-peace","rest","rest-in-me","rest-in-the-lord","rise","shine","steadiness","still-you-see-me","strength-in-weakness","surrender"],["take-me","the-little-things","the-new-has-come","the-word-made-flesh","three-days","trust-first","walk-humbly","you-know-me","you-stayed","your-peace","yours"]]
const S = '/private/tmp/claude-501/s/398902232225/scratchpad'
const R = '/Users/jnskm/Documents/Code/jnskm.github.io'
const SCHEMA = { type: 'object', required: ['songs', 'not_checked'], properties: {
  songs: { type: 'array', items: { type: 'object', required: ['slug', 'is_this_song', 'complete', 'defects', 'evidence'], properties: {
    slug: { type: 'string' }, is_this_song: { type: 'boolean' }, complete: { type: 'string', enum: ['yes', 'no', 'uncertain'] },
    evidence: { type: 'string' },
    defects: { type: 'array', items: { type: 'object', required: ['line', 'problem', 'certain'], properties: { line: { type: 'string' }, problem: { type: 'string' }, suggestion: { type: 'string' }, certain: { type: 'boolean' } } } } } } },
  not_checked: { type: 'array', items: { type: 'string' } } } }
phase('Verify')
const out = await parallel(G.map((g, i) => () => {
  const rec = `${R}/work/site-fixes/45${'abcdef'[i]}-verify-lyrics-V01.md`
  return agent(`Check the lyrics that were just added to song pages of a public music website. Aim for about 5 minutes. Songs: ${g.join(', ')}.

Your FIRST tool call creates the record file ${rec} (YAML header: task site-fixes, chunk 45${'abcdef'[i]} verify-lyrics, version V01, description, status, created, produced_by, inputs with sha256, method, verification, limits, supersedes none; then a "VERDICT UP FRONT" section). Append after each song and keep the verdict current. Mirror the structured result so far to ${rec.replace('.md', '.partial.json')}. The repository is public: put no more than a few words of any lyric line in the record, and no private data.

Sources:
- Page: ${R}/_music/<slug>.md, the text inside <pre class="lyrics-content">.
- Source file name per song: ${S}/lyrics2.json, key "source" (do not use its "lyrics" as evidence: the pages were written from it).
- Exported slides: folders of PNG images in /Users/jnskm/Documents/JNSKM/JNSKM_YouTube/DDD/Christian_Songs/ named like the source file without its extension. View some of the slides of at least four of your songs, including the first and last lyrics slides, and compare text and order. Some songs have no folder.
- Audio transcripts by Whisper (with recognition errors; phrases such as "We are now at the end of the road", "I'm going to make a..." and "이 노래는 제가 제일 좋아하는 곡이에요" are recognition errors on instrumental parts; Korean lines are sometimes translated into English): ${S}/tr/<slug>.json, and for some songs ${S}/tr3/<slug>.json and ${S}/tr4/<slug>.json (short overlapping windows).

For every song report: is the text this song (not another song's text); is it complete and in the order that is sung (verses missing on the page, verses on the page that are not sung, a chorus that is sung more often than written is NOT a defect); spelling and grammar errors in English and Korean; stray text (slide notes, titles, numbers, wrong symbols), broken lines or stanzas. Set certain=false when only the transcript supports the problem. The owner wrote the songs: informal forms (rushin', gon') and style are not defects. Report whether something is true separately from whether it matters.

Do not edit any file except your two record files. The source folder is read only. No git commands that change anything. If this brief is factually wrong, report it and stop; do not correct it silently.`, { label: `lyrics ${i + 1}`, phase: 'Verify', schema: SCHEMA, agentType: 'verifier' })
}))
return out.map((r, i) => r ? { group: i + 1, not_checked: r.not_checked, checked: r.songs.length, problems: r.songs.filter(s => !s.is_this_song || s.complete !== 'yes' || s.defects.length) } : { group: i + 1, failed: true })