export const meta = {
  name: 'addressable-reachability',
  description: 'Trace whether this Jekyll site calls the addressable 2.9.0 functions named in Dependabot alerts 6-11, then verify each trace with an instrumented build',
  phases: [
    { title: 'Reachability', detail: 'one agent per affected addressable code area: static trace through gem sources and site files' },
    { title: 'Verify', detail: 'one skeptic per area: re-check the trace, run a jekyll build with a TracePoint on Addressable' },
    { title: 'Pages build', detail: 'which gem versions the GitHub Pages legacy build uses' },
  ],
}

const A = args
const OUT = A.repo + '/work/dependabot-addressable'

const AREAS = [
  {
    key: 'idna-display', reachN: '03', verifyN: '06', alerts: 'Dependabot alerts 10 (GHSA-9crm-g4mf-wc5j, medium) and 11 (GHSA-539f-xcgw-2gjg, low)',
    fns: '`Addressable::IDNA.to_unicode` (pure-Ruby implementation, lib/addressable/idna/pure.rb) and `Addressable::URI#display_uri`, plus any addressable method that calls either of them',
    risk: 'a URI whose displayed host differs from its real host (invalid Punycode A-labels, or bidi/invisible characters decoded from xn-- labels). Only the displayed form is affected; parsing, host, normalized_host and connections are not.',
  },
  {
    key: 'normalize-path', reachN: '04', verifyN: '07', alerts: 'Dependabot alerts 6 (GHSA-8gmh-2hhj-2hv9, medium) and 9 (GHSA-qq38-m9mg-xjj5, medium)',
    fns: '`Addressable::URI.normalize_path` and every addressable method that calls it (the advisories name URI#normalize, #normalized_path, #==, #===, #join; confirm the list from the 2.9.0 source)',
    risk: 'alert 6: wrong resolution of ".." segments (/../../public/x/../../secret normalizes to /public/x/secret instead of /secret), which matters when a normalized path is checked against an allowlist; alert 9: time quadratic in the number of nested dot segments (a 20 KB path took 0.86 s on this machine).',
  },
  {
    key: 'template-match', reachN: '05', verifyN: '08', alerts: 'Dependabot alerts 7 (GHSA-j82w-28jv-3pmj, medium) and 8 (GHSA-9f42-57jx-vpp3, medium)',
    fns: '`Addressable::Template#match` and `Addressable::Template#extract` (Template#expand is not affected)',
    risk: 'regular-expression backtracking with exponential or polynomial time when a crafted URI is matched against a template with exploded or multi-variable expressions. Exploitable on MRI Ruby < 3.2 (this machine runs 3.1.2).',
  },
]

const CONTEXT = `
Context (facts established in chunks 01-02; files are in ${OUT}):
- Repository: ${A.repo} (Jekyll site, branch task/dependabot-addressable). Gemfile.lock now locks addressable 2.9.1 (commit c586073); before that it locked 2.9.0 (commit e3a2da1). Dependabot alerts 6-11 concern 2.9.0.
- Local Ruby: frum Ruby 3.1.2, run as \`ruby -S bundle ...\` (Bundler 2.6.8). The \`bundle\` on PATH is a different Ruby; do not use it.
- Installed gem sources: ${A.gems}/<name>-<version>. Versions are in ${A.repo}/Gemfile.lock. Both addressable-2.9.0 and addressable-2.9.1 are installed there. Read the 2.9.0 source for call graphs.
- Scratch bundles: BUNDLE_GEMFILE=${A.scratch}/build/before/Gemfile loads addressable 2.9.0; ${A.scratch}/build/after/Gemfile loads 2.9.1. Both use public_suffix 6.0.2 because public_suffix 7.0.5 needs Ruby >= 3.2.
- The site is deployed by GitHub Pages, build_type "legacy", branch main. The local build is \`jekyll build\` / \`bin/serve\` (jekyll serve on 127.0.0.1:4000). There is no _plugins directory.
- External data enters the repository through .github/workflows/check-new-music.yml (runs scripts/check_new_music.py and commits to main) and through other Python scripts in scripts/ (e.g. fetch_streaming_urls.py). Treat text that originates from YouTube, streaming services or any other outside source as untrusted input; treat text the site owner writes by hand as trusted.
- Site source to search: ${A.repo} excluding _site, .jekyll-cache, work, .git. Relevant folders: _layouts, _includes, _config.yml, top-level *.md/*.html, _music, _posts, _books, _playlists, _videos, _bible_studies, _data, data, assets/js, scripts, bin, site-steward, .github/workflows.
`

const RULES = `
Rules for this task:
- Do not modify any file other than your own output file. Do not run git add/commit (the main session commits). Do not change Gemfile or Gemfile.lock, do not run bundle install/update/lock in the repository directory, and do not write into ${A.repo}/_site.
- Keep the work to about 5 minutes: read at most about 20 files; use grep to find call sites instead of reading whole gems.
- Every claim about code must cite file:line. Say "not verified" for anything you did not check.
- Write your output file in the plain technical register required by the communication rules in CLAUDE.md, with the chunk file header described in CLAUDE.md ("Chunk file headers"). Use exactly these header fields and leave the PENDING values as they are; the main session fills them after the run:
---
task: dependabot-addressable
chunk: "<NN> <chunk-name>"
version: V01
description: <one line>
status: done
created: <output of: date '+%Y-%m-%dT%H:%M:%S%z'>
started: <date output when you began>
finished: <date output when you finished>
produced_by:
  session_id: ${A.session}
  model: <your model id>
  mode: workflow agent
  workflow_run_id: PENDING
  agent_id: PENDING
  label: <your label>
  tools: [<tools you used>]
  transcript: PENDING
inputs:
  - file: <path of each file you relied on>
    sha256: <shasum -a 256 output>
    commit: <git commit containing it for repository files; "not in git (installed gem)" for gem files>
method:
  prompt: PENDING
  workflow_script: work/dependabot-addressable/reachability-workflow.js
  steps: [<the steps you took, including exact commands>]
verification: <how you checked your result, and the outcome>
limits: <what you did not check or cover>
supersedes: none
---
- Run \`date '+%Y-%m-%dT%H:%M:%S%z'\` when you start and when you finish, and put the values in the header.
`

const REACH_SCHEMA = {
  type: 'object',
  properties: {
    area: { type: 'string' },
    output_file: { type: 'string' },
    in_gem_callers: { type: 'array', items: { type: 'string' }, description: 'addressable methods that call the affected functions, with file:line' },
    call_sites: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          location: { type: 'string', description: 'file:line of the call' },
          method_called: { type: 'string' },
          reached_from: { type: 'string', description: 'jekyll build, jekyll serve, a site script, or not reached' },
          input_source: { type: 'string', description: 'where the argument comes from: owner-written content, external data, HTTP request, config' },
        },
        required: ['location', 'method_called', 'reached_from', 'input_source'],
      },
    },
    reachable_local_build: { type: 'string', enum: ['yes', 'no', 'unknown'] },
    untrusted_input_reaches: { type: 'string', enum: ['yes', 'no', 'unknown'] },
    conclusion: { type: 'string' },
    open_questions: { type: 'array', items: { type: 'string' } },
  },
  required: ['area', 'output_file', 'in_gem_callers', 'call_sites', 'reachable_local_build', 'untrusted_input_reaches', 'conclusion', 'open_questions'],
}

const VERIFY_SCHEMA = {
  type: 'object',
  properties: {
    area: { type: 'string' },
    output_file: { type: 'string' },
    trace_result: { type: 'string', description: 'what the TracePoint build recorded for the affected methods: method names, call counts, sample arguments' },
    claims_checked: { type: 'integer' },
    refuted_claims: { type: 'array', items: { type: 'object', properties: { claim: { type: 'string' }, evidence: { type: 'string' } }, required: ['claim', 'evidence'] } },
    missed_call_sites: { type: 'array', items: { type: 'string' } },
    verdict: { type: 'string', enum: ['confirmed', 'partly_refuted', 'refuted'] },
    corrected_conclusion: { type: 'string' },
  },
  required: ['area', 'output_file', 'trace_result', 'claims_checked', 'refuted_claims', 'missed_call_sites', 'verdict', 'corrected_conclusion'],
}

function reachPrompt(a) {
  const file = `${OUT}/${a.reachN}-reach-${a.key}-V01.md`
  return `Task: determine whether this Jekyll site's builds call the addressable functions named in ${a.alerts}, and whether untrusted input can reach them.

Affected functions: ${a.fns}.
Effect of the vulnerability: ${a.risk}
${CONTEXT}
Steps:
1. In ${A.gems}/addressable-2.9.0/lib, list every method that calls the affected functions, directly or through other addressable methods (file:line).
2. Search all installed gems locked in Gemfile.lock (jekyll, jekyll-feed, jekyll-paginate, liquid, kramdown, jekyll-sass-converter, i18n, terminal-table, mercenary, pathutil, listen, em-websocket, webrick and the rest) for calls to the affected functions and to the callers from step 1. Search for "Addressable" first, then narrow.
3. For each call site, determine whether it runs during \`jekyll build\`, during \`jekyll serve\` (including request handling in jekyll's serve servlet and livereload), or never for this site. Check the site's templates and config for the Liquid filters or features that lead to it.
4. For each reached call site, determine where its argument comes from (owner-written text, data written by scripts/check_new_music.py or other scripts from outside sources, HTTP requests to the dev server, _config.yml).
5. Check ${A.repo}/scripts, bin, site-steward and .github/workflows for Ruby code that uses addressable.
6. Write the result to ${file} with the header described below, then return the structured result.
${RULES}`
}

function verifyPrompt(a, reach) {
  const reachFile = `${OUT}/${a.reachN}-reach-${a.key}-V01.md`
  const file = `${OUT}/${a.verifyN}-verify-${a.key}-V01.md`
  return `Task: check a reachability analysis and try to refute it. The analysis covers the addressable functions named in ${a.alerts}: ${a.fns}.

The analysis file is ${reachFile}. Its structured summary:
${JSON.stringify(reach, null, 2)}

Effect of the vulnerability: ${a.risk}
${CONTEXT}
Steps:
1. Read ${reachFile}. List each factual claim (call sites, file:line citations, "not reached" statements, input-source statements).
2. Check each claim against the 2.9.0 source in ${A.gems}. Search independently for call sites the analysis did not list (grep for the method names and for "Addressable" across all locked gems and the site).
3. Dynamic check: run a jekyll build of this site with addressable 2.9.0 and a TracePoint that records every call to methods defined in the Addressable module (count per method, and the first 3 argument values for the affected methods). Use:
   cd ${A.repo} && BUNDLE_GEMFILE=${A.scratch}/build/before/Gemfile ruby -S bundle exec ruby <your script>
   Put your script and the build destination under ${A.scratch}/verify-${a.key}/ (create it). In the script: require "jekyll", enable a TracePoint for :call and :c_call that filters on tp.defined_class whose name (or singleton's attached object name) starts with "Addressable", then run Jekyll::Commands::Build.process("source" => "${A.repo}", "destination" => "${A.scratch}/verify-${a.key}/site", "quiet" => true). Print the counts.
4. If the analysis says the jekyll serve servlet reaches an affected function, or says it does not, check that statement by reading jekyll-4.3.4/lib/jekyll/commands/serve*.rb; you do not need to start the server.
5. Default to reporting a claim as refuted if your evidence contradicts it; report it as unverified if you could not check it.
6. Write your result to ${file} with the header described below (list ${reachFile} as an input with its sha256), then return the structured result. Do not edit ${reachFile}.
${RULES}`
}

function pagesPrompt() {
  const file = `${OUT}/09-pages-build-V01.md`
  return `Task: determine which gem versions the GitHub Pages legacy build uses for this repository, and whether it reads the repository's Gemfile or Gemfile.lock.
${CONTEXT}
Questions:
1. For a GitHub Pages site with build_type "legacy" (deploy from branch, no custom Actions workflow), does GitHub read the repository's Gemfile / Gemfile.lock, or does it use the github-pages gem's pinned versions? Cite GitHub documentation.
2. Which Jekyll version does that build use, and which addressable version? (https://pages.github.com/versions.json lists the pinned gems; addressable may not be listed because it is a transitive dependency. If it is not listed, say so and do not guess.)
3. Does the deployed build use any Liquid filter or plugin that calls Addressable::URI.normalize_path callers, IDNA.to_unicode / display_uri, or Template#match / #extract? Answer only from what you can cite; mark the rest unverified.
Limits: fetch at most 4 web pages. Use WebSearch or WebFetch if available; if no web tool is available, say so and answer from the repository and installed gems only.
Write the result to ${file} with the header described below (list each URL you read as an input with the date fetched instead of sha256), then return a short plain-text summary with the citations.
${RULES}`
}

const pagesP = agent(pagesPrompt(), { label: 'pages-build', phase: 'Pages build' })

const results = await pipeline(
  AREAS,
  a => agent(reachPrompt(a), { label: `reach:${a.key}`, phase: 'Reachability', schema: REACH_SCHEMA }),
  (reach, a) => reach
    ? agent(verifyPrompt(a, reach), { label: `verify:${a.key}`, phase: 'Verify', schema: VERIFY_SCHEMA }).then(v => ({ area: a.key, reach, verify: v }))
    : { area: a.key, reach: null, verify: null },
)

const pages = await pagesP
return { results, pages }
