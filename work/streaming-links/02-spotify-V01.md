---
task: streaming-links
chunk: "02 spotify"
version: V01
description: Spotify Web API access rules, and oEmbed validation of the Spotify links in _music
status: done
created: 2026-12-22 11:40:18 PST
started: 2026-12-22 11:40:18 PST
finished: 2026-12-22 11:42:19 PST
produced_by: workflow agent; model claude-opus-5-6; tools Bash, WebFetch, WebSearch, ToolSearch; session, run and agent IDs not visible to the agent
inputs:
  - {file: scripts/check_new_music.py, version: none, sha256: e6cfa2f8532a3e560ef4d1e7ec792aadb1d1345786a883badab7eb65d8e1f607, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/a-place-for-me.md, version: none, sha256: e9742167743fa36b450a2fb0d1da491269e0c33ecfc1cefaf1c82f87759de51c, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/beloved.md, version: none, sha256: f895c03dc4ec87e4f662c1e4ac3f7c85f79cf4ef6b30bbe69877a2c4381f1eb5, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/christ-in-me.md, version: none, sha256: 3bfe3162bbe82d641bb6a71dc0eede83e29778b1b7017ca4f21fe5629b858574, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/come-and-rest.md, version: none, sha256: 6141e0e07f476389ef989a877338e8aeed4bf261c7ac79ddd889adff4b70335a, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/dance-sing-celebrate.md, version: none, sha256: ace6c8e5a14f43c0ec42562c62e3aee959de2c9c7778d7e0fe69494df10301f8, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/faithful-and-true.md, version: none, sha256: 2284bb1b61e0eea836b01075739a62666c45d6362803101a8635ad9bf1e9e56f, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/forever.md, version: none, sha256: 921aeb02a41f96404da0283265d7477c9091cb00fe746818b34c6f2c9d634454, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/gold-in-the-fire.md, version: none, sha256: 10055a822efc79c9cc3d6e9e4ddd82726ad62464c6bf20ac4862cea27d437112, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/hidden.md, version: none, sha256: 803db2a976cd1e36832735be5c559549689e639252183b26a3ef1d2b671a132d, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/home.md, version: none, sha256: caa2fbef9aa7dbb000a3ca3de6f5cbbc225b874f63fe4a78ad3e4cbb65acf5fb, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/more-of-you.md, version: none, sha256: 648e3177a33e5cc5ce401edd1e1c5b21753de3173e8756ae1a9e2ac70e4e1d6d, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/one-more-step.md, version: none, sha256: 2ffa4295d925c33f6d43076a5d36644354973133a8698acd5f350a8dc3e5f5f2, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/persist.md, version: none, sha256: 2b9013e46d5d38f530a64dc97989ea4810016f8dbfc902fcff1a8dc8b838bc82, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/rest-in-me.md, version: none, sha256: 11028a4786dbccca90fe92edecb5e096293060218a3857023661633498f64b98, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/shine.md, version: none, sha256: 9d6eb1dc078e9e1cbce7151769e779896d0bf0b852c6225904c77e6b30bf57bd, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/strength-in-weakness.md, version: none, sha256: 8e453a9b52852d9245579249d45e1d3771090f7073f24e150cc6747151e76ba7, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/thank-you-Jesus.md, version: none, sha256: 68d581a9f1334438e2acea74ccd60ca0ca3ba7600c2b8499089a3b1799e61862, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/trust-first.md, version: none, sha256: f24d3661a69948685c654b32d78cc98ba59852bb02871a0162bfc5aa4cb2336f, commit: b6773219686bc6f42ee59dd6339319253771f753}
  - {file: _music/you-know-me.md, version: none, sha256: 70ff934c981b2d5be3ff11bf344cbbfdb64499b6c4b468777645a03b8ae322df, commit: b6773219686bc6f42ee59dd6339319253771f753}
method: Listed all song files, extracted every Spotify URL, removed the query string, sent one oEmbed GET per URL with a 1.1 s pause, compared titles ignoring case. Read Spotify documentation through WebFetch, which returns a model-written summary of each page. Read the token and search functions in scripts/check_new_music.py. Prompt summary - test Spotify as a link source, state who can use client credentials, the meaning of invalid_client, owner steps, and validate existing links by oEmbed; the full prompt is in the workflow script and is not copied here.
verification: title counts computed by script from HTTP responses; documentation quotes not compared with the raw HTML; not independently verified
limits: see "Not checked"
supersedes: none
---
## VERDICT UP FRONT
- Discovery: Spotify can be used unattended only with working credentials. The documentation says the app owner needs Spotify Premium.
- Validation without credentials: oEmbed returned HTTP 200 for 19 of 19 existing links (19 distinct URLs); 19 titles match ignoring case, 13 match exactly. oEmbed returns no artist and has no search, so it cannot find links or confirm the artist.
- `invalid_client` means the Client ID or Client Secret is wrong. The documentation does not tie it to a Premium lapse.
- No API search was run, so the number of the other songs present on Spotify is unknown.

## Evidence
### Access rules
- Client credentials: for public catalog data (search, artist, album, track); token lasts one hour, no user. https://developer.spotify.com/documentation/web-api/tutorials/client-credentials-flow
- Tiers: new apps start on Personal: "The app owner needs Spotify Premium"; for a "personal, non-commercial project". Business needs a registered business, verification and approval. https://developer.spotify.com/documentation/web-api/concepts/access-tiers
- "Your account needs Spotify Premium to use the Web API." https://developer.spotify.com/documentation/web-api/concepts/apps
- Search: limit default 5, maximum 10; `market` is needed when there is no user country, otherwise content is considered unavailable. https://developer.spotify.com/documentation/web-api/reference/search
- Artist albums: still available, limit default 5, maximum 10, paged by offset. https://developer.spotify.com/documentation/web-api/reference/get-an-artists-albums and https://developer.spotify.com/documentation/web-api/tutorials/february-2026-migration-guide
- Token endpoint errors: https://developer.spotify.com/documentation/web-api/concepts/authorization
- Terms prohibit scraping, crawling and indefinite storage of Spotify Content: https://developer.spotify.com/terms . Policy limits commercial use and requires a link back: https://developer.spotify.com/policy . Whether this site qualifies as non-commercial, and whether storing links is acceptable, is for the owner to decide.
- open.spotify.com/robots.txt disallows ClaudeBot, so no album pages were fetched to read the artist.

### Owner steps
1. Confirm the account that owns the app has active Spotify Premium.
2. Sign in at https://developer.spotify.com/dashboard and open the app. If it is missing, choose Create app (name, description, one redirect URI, accept the terms, Save).
3. Copy the Client ID; select View client secret and copy it. If there is doubt, select Rotate client secret and copy the new one.
4. In GitHub, Settings > Secrets and variables > Actions: set secrets SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET, both from the same app, and variable SPOTIFY_ARTIST.
5. Run the workflow manually with `test_spotify` selected.

### Existing script (read, not changed)
- `search_spotify_url` returns the first result credited to the artist and does not compare the title. A search for "Rest" could return another song by the same artist.
- The search request sends no `market`.

### Artist name
The Spotify links do not give it through oEmbed. The peer record 01-apple-V01.md reports JNSKM on Apple Music; this agent did not verify that name on Spotify.

### oEmbed results (https://open.spotify.com/oembed?url=<link>)
| File | Site title | oEmbed title | HTTP | URL |
|---|---|---|---|---|
| _music/a-place-for-me.md | A Place For Me | A Place For Me | 200 | https://open.spotify.com/album/6epcfaqfwrWaNqWB5soNmh |
| _music/beloved.md | Beloved | Beloved | 200 | https://open.spotify.com/album/5wmXFPG5Hcy2FyaA7ykv4G |
| _music/christ-in-me.md | Christ In Me | Christ in Me | 200 | https://open.spotify.com/album/1iFMzBA3RW42jhZWA3hftR |
| _music/come-and-rest.md | Come And Rest | Come And Rest | 200 | https://open.spotify.com/album/1I85yh2eaiHudUGf52ZUZ4 |
| _music/dance-sing-celebrate.md | Dance, Sing, Celebrate | Dance, Sing, Celebrate | 200 | https://open.spotify.com/album/5lLrtbXj5Nj8fafKTEzXm0 |
| _music/faithful-and-true.md | Faithful And True | Faithful and True | 200 | https://open.spotify.com/album/3MkVPQPRZnUj1tkbWYvRLc |
| _music/forever.md | Forever | Forever | 200 | https://open.spotify.com/album/7pMzAp1sIz3UblWJkzFdT3 |
| _music/gold-in-the-fire.md | Gold In The Fire | Gold in the Fire | 200 | https://open.spotify.com/album/4o3RqTHSlhq0XjLR1uCYAe |
| _music/hidden.md | Hidden | Hidden | 200 | https://open.spotify.com/album/4BJh2NMsv0p2TiE4u4406h |
| _music/home.md | Home | Home | 200 | https://open.spotify.com/album/5oe5XjejunkW5HvakRs838 |
| _music/more-of-you.md | More Of You | More of You | 200 | https://open.spotify.com/album/3eAjok7enQ8tYVEi7BsxCH |
| _music/one-more-step.md | One More Step | One More Step | 200 | https://open.spotify.com/album/04s6k1J66TesmhUNklI44C |
| _music/persist.md | Persist | Persist | 200 | https://open.spotify.com/album/0BGLmmFbVeN1s9Fx09j3PN |
| _music/rest-in-me.md | Rest In Me | Rest in Me | 200 | https://open.spotify.com/album/1JFMH4bYAeDxCS5mSKupZt |
| _music/shine.md | Shine | Shine | 200 | https://open.spotify.com/album/6qLJw7uQc8RCova4fPGuQT |
| _music/strength-in-weakness.md | Strength In Weakness | Strength in Weakness | 200 | https://open.spotify.com/album/1ZBTfUqVsGySjn8FVj2ICd |
| _music/thank-you-Jesus.md | Thank You, Jesus | Thank You, Jesus | 200 | https://open.spotify.com/album/3sH1cMFa6Hy4ATWx8vJSvU |
| _music/trust-first.md | Trust First | Trust First | 200 | https://open.spotify.com/album/1kplUwEYMu9ulsVlPm0M9o |
| _music/you-know-me.md | You Know Me | You Know Me | 200 | https://open.spotify.com/album/76Uwkw9kHKwUKTmEfQhGoR |

## Not checked
- Any authenticated call: token, search, artist albums.
- Which cause applies to this app's invalid_client; credentials and dashboard were not viewed.
- The artist credited on the 19 links; oEmbed validates the title only.
- Song files without a Spotify link.
