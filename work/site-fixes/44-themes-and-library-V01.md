---
task: site-fixes
chunk: 44 themes-and-library
version: V01
description: Themes for the 22 songs added in chunk 38, and a rebuild of the song library, playlists and homepage data.
status: done locally; 21 theme sets wait for the owner's approval; not pushed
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
  The owner approved only the themes of exactly-as-you-are (2026-12-24, answer 2). All I Got, Lean and Look To Jesus
  have no local audio or lyrics: their themes come from the title and Bible verse. Transcripts contain errors.
  The first "started" time is an estimate.
supersedes: none
---
| Song | Themes | Status |
|---|---|---|
| All I Got (Mark 12:44) | surrendered, trusting | proposed |
| Check The Heart (1 Samuel 16:7) | forgotten, loved | proposed |
| Either Way (Romans 8:28) | anxious, afraid, trusting | proposed |
| Everything To Me (Psalm 73:25-26) | surrendered, trusting, loved | proposed |
| Exactly As You Are (Ephesians 1:4-5) | striving, ashamed, loved | approved |
| God With Us (Psalm 16:11) | afraid, peaceful, joyful | proposed |
| God's Got Me (John 16:33) | anxious, discouraged, trusting | proposed |
| In His Love (Romans 8:38-39) | afraid, loved | proposed |
| Keep Going (Philippians 1:6) | discouraged, weary, hopeful | proposed |
| Lean (Proverbs 29:25) | afraid, trusting | proposed |
| Life Will Change (2 Corinthians 5:17) | restored, hopeful | proposed |
| Look To Jesus (Isaiah 26:3) | anxious, peaceful, trusting | proposed |
| Love Is Not Easy (John 15:13) | weary, loved | proposed |
| Need Time Alone (Mark 1:35) | weary, resting, peaceful | proposed |
| New Perspective (2 Corinthians 4:17-18) | discouraged, weary, hopeful | proposed |
| Not My Will (Luke 22:42) | afraid, surrendered, trusting | proposed |
| Real Love (1 John 4:10) | loved, grateful | proposed |
| Set Free (Galatians 5:1) | striving, restored, joyful | proposed |
| Show Up (1 Corinthians 4:2) | discouraged, weary, called | proposed |
| Unlovable (Romans 5:8) | ashamed, guilty, loved | proposed |
| Walk Humbly (Micah 6:8) | proud, surrendered, restored | proposed |
| You See Me (Isaiah 43:1) | ashamed, restored, loved | proposed |
