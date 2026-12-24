---
task: site-fixes
chunk: 44 themes-and-library
version: V01
description: Themes for the 22 songs added in chunk 38, and a rebuild of the song library, playlists and homepage data.
status: done; all 22 theme sets approved by the owner; not pushed
created: 2026-12-24 10:58
started: 2026-12-24 10:45 (approximate)
finished: 2026-12-24 10:58
produced_by: {session: 44bd8422-5731-4d28-b585-b02ba0981077, model: claude-opus-5-6, how: inline, tools: [Bash]}
inputs:
  - {file: data/library/songs.json, sha256: d7ba098018accd0eaff2517dc8189d6b878118d6ecfa4b1eb8c04b9db9f8e1a1, commit: 1fa0f21}
  - {file: "_music/*.md", commit: 1fa0f21}
  - {file: "Whisper medium transcripts of the .wav files", commit: not committed}
method: |
  build_song_library.py now takes the title from the song page, and gives the page of a shared title to the song
  whose Bible reference is on it. Then: build_song_library, 44_themes.py, build_song_library, build_scripture_library,
  build_playlists, build_library, build_moments.
verification: |
  98 released songs (76 before), 13 not released. Every playlist kept its songs. 98 song pages have the same text as the
  live build; 149 pages and 1597 internal links without problems; homepage and import tests: 0 failures. The author ran
  these checks; no independent check.
limits: |
  The owner approved exactly-as-you-are (2026-12-24, answer 2) and the other 21 sets (2026-12-24, "The themes look good."). All I Got, Lean and Look To Jesus
  have no local audio or lyrics: their themes come from the title and Bible verse. Transcripts contain errors.
  The first "started" time is an estimate.
supersedes: none
---
| Song | Themes | Status |
|---|---|---|
| All I Got (Mark 12:44) | surrendered, trusting | approved |
| Check The Heart (1 Samuel 16:7) | forgotten, loved | approved |
| Either Way (Romans 8:28) | anxious, afraid, trusting | approved |
| Everything To Me (Psalm 73:25-26) | surrendered, trusting, loved | approved |
| Exactly As You Are (Ephesians 1:4-5) | striving, ashamed, loved | approved |
| God With Us (Psalm 16:11) | afraid, peaceful, joyful | approved |
| God's Got Me (John 16:33) | anxious, discouraged, trusting | approved |
| In His Love (Romans 8:38-39) | afraid, loved | approved |
| Keep Going (Philippians 1:6) | discouraged, weary, hopeful | approved |
| Lean (Proverbs 29:25) | afraid, trusting | approved |
| Life Will Change (2 Corinthians 5:17) | restored, hopeful | approved |
| Look To Jesus (Isaiah 26:3) | anxious, peaceful, trusting | approved |
| Love Is Not Easy (John 15:13) | weary, loved | approved |
| Need Time Alone (Mark 1:35) | weary, resting, peaceful | approved |
| New Perspective (2 Corinthians 4:17-18) | discouraged, weary, hopeful | approved |
| Not My Will (Luke 22:42) | afraid, surrendered, trusting | approved |
| Real Love (1 John 4:10) | loved, grateful | approved |
| Set Free (Galatians 5:1) | striving, restored, joyful | approved |
| Show Up (1 Corinthians 4:2) | discouraged, weary, called | approved |
| Unlovable (Romans 5:8) | ashamed, guilty, loved | approved |
| Walk Humbly (Micah 6:8) | proud, surrendered, restored | approved |
| You See Me (Isaiah 43:1) | ashamed, restored, loved | approved |
