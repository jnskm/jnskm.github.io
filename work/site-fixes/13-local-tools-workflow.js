export const meta = {
  name: 'local-tool-fixes',
  description: 'Fix the confirmed defects in the local tools of the jnskm.com repository, then verify and review the changes',
  phases: [{ title: 'Implement', detail: '4 implementers, one contract each' }, { title: 'Verify', detail: '3 independent verifiers' }, { title: 'Review', detail: 'code clarity of all changed files' }],
}
const REPO = '/Users/jnskm/Documents/Code/jnskm.github.io'
const OUT = REPO + '/work/site-fixes'
const TMP = '/private/tmp/claude-501/s/897870615757/scratchpad'
const common = (rec) => `
CONTEXT: ${REPO} is a public Jekyll site. The contracts are in ${OUT}/13-contracts-V01.md; read that file first after creating your record. Background on the defects: work/site-review/03-*, 04-*, 07-*, 08-* V01.md in the same repository.
RULES
- Record file: ${OUT}/${rec}-V01.md, created with your FIRST tool call and updated after every check. YAML front matter: task: site-fixes; chunk; version: V01; description; status; created; started; finished (times from the date command, or "not available" if you have no Bash); produced_by; inputs (with sha256 and commit where you can run commands); method; verification; limits; supersedes: none. Then a "VERDICT UP FRONT" block, rewritten after each unit of work, then evidence with the commands and their output. Mirror the structured result to ${OUT}/${rec}-V01.partial.json.
- Other agents work in the same working tree at the same time on other files. Do not commit, stage, stash, switch branches or reset. Do not edit files outside your scope.
- Do not read .env or .env.local. Do not call api.tinify.com or the Anthropic API; replace them with local mocks. Never run the migration scripts, compressors, title splitter or edit server against the real repository data: copy or clone to a new folder under ${TMP} and run there.
- Stop only processes you started, by their process id. Port 4000 on this Mac is in use by Docker; use other ports.
- Inside the Bash tool, set -e has no effect; end required steps with "|| exit 1" or use a script file run with /bin/bash.
- Finish in about 5 minutes. If the brief or contract is factually wrong, report it and stop that item; do not correct it silently.
- State facts plainly; no figurative language.`
const IMPL = { type: 'object', required: ['summary', 'files_changed', 'tests_run', 'contract_items', 'brief_errors', 'not_done'], properties: {
  summary: { type: 'string' }, files_changed: { type: 'array', items: { type: 'string' } }, tests_run: { type: 'string' },
  contract_items: { type: 'array', items: { type: 'object', required: ['item', 'met', 'evidence'], properties: { item: { type: 'string' }, met: { type: 'boolean' }, evidence: { type: 'string' } } } },
  brief_errors: { type: 'array', items: { type: 'string' } }, not_done: { type: 'array', items: { type: 'string' } } } }
const DEFECTS = { type: 'array', items: { type: 'object', required: ['location', 'defect', 'is_true', 'matters', 'evidence', 'introduced_by_change', 'suggested_fix'], properties: {
  location: { type: 'string' }, defect: { type: 'string' }, is_true: { type: 'string', enum: ['reproduced', 'read-only', 'uncertain'] }, matters: { type: 'string' },
  evidence: { type: 'string' }, introduced_by_change: { type: 'boolean' }, suggested_fix: { type: 'string' } } } }
const VER = { type: 'object', required: ['verdict', 'contract_items', 'defects', 'not_checked'], properties: {
  verdict: { type: 'string' }, defects: DEFECTS, not_checked: { type: 'array', items: { type: 'string' } },
  contract_items: { type: 'array', items: { type: 'object', required: ['item', 'holds', 'evidence'], properties: { item: { type: 'string' }, holds: { type: 'boolean' }, evidence: { type: 'string' } } } } } }
const impl = (n, name, files, extra) => agent(`Implement contract ${n} (${name}). You may edit only: ${files}, plus your record files and one test file ${extra}.
Keep the change to the listed scripts at 50 changed lines or fewer (added plus removed, git diff --stat), and the test file at 50 lines or fewer. Make the smallest change that meets the contract; do not reformat or restructure other code. The test must run the changed lines and must fail on the version at commit cca2280 (get it with git show cca2280:<path>); show both runs in the record. Put the final git diff of your files in the record.
${common(`${n}-${name}`)}`, { label: `implement:${name}`, phase: 'Implement', agentType: 'implementer', schema: IMPL })
const verify = (n, name, type, what, results) => agent(`Independently check changes that other agents made in the working tree (git diff cca2280 -- <files>). ${what}
Write your own tests with inputs that differ from the implementers' tests; do not rely on their results. For every contract item say whether it holds. Then look for defects outside the contract that the change introduced. State separately whether a defect is true and whether it matters. Do not fix anything.
Implementer reports (claims to check): ${JSON.stringify(results)}
${common(`${n}-${name}`)}`, { label: `verify:${name}`, phase: 'Verify', agentType: type, schema: VER })

const groups = await parallel([
  async () => {
    const i = await impl('13a', 'edit-server', 'scripts/edit_server.py and bin/serve', OUT + '/test_edit_server.py')
    return { i: [i], v: await verify('13e', 'verify-edit-server', 'adversary-operational', 'Contract 13a: scripts/edit_server.py and bin/serve. Try to write to a song file from another web origin, by DNS rebinding, with a missing or null Origin, with text/plain, with malformed lengths. If Google Chrome is available, confirm in headless Chrome that a page on an allowed origin can load and save a section (the ports in the test copy may be changed) and that a page on another origin cannot. Check bin/serve with a stub in place of Jekyll for Ctrl-C to the process group, TERM and normal exit.', [i]) }
  },
  async () => {
    const i = await impl('13b', 'migration-and-lesson-titles', 'scripts/migrate_to_github_io.sh, scripts/migrate_to_github_io_simple.sh, MIGRATION_GUIDE.md and scripts/split_lesson_titles.py', OUT + '/test_split_titles.py')
    return { i: [i], v: await verify('13f', 'verify-migration-and-titles', 'verifier', 'Contract 13b: the two migration scripts, MIGRATION_GUIDE.md and scripts/split_lesson_titles.py. Run the migration scripts only in a clone in which every absolute path to the real repository is replaced by the clone path. For the splitter, test on a copy of data/library/books: unchanged data, chunks with the key removed, two chunks with the same title of which one has a subtitle, replies with missing, null and malformed entries.', [i]) }
  },
  async () => {
    const i = await parallel([
      () => impl('13c', 'ruby-compression', 'scripts/compress_images.rb and scripts/watch_images.rb', OUT + '/test_compress_ruby.rb'),
      () => impl('13d', 'shell-compression', 'scripts/compress_images.sh, scripts/setup_local_compression.sh and scripts/README.md', OUT + '/test_compress_shell.sh'),
    ])
    return { i, v: await verify('13g', 'verify-compression', 'verifier', 'Contracts 13c and 13d: scripts/compress_images.rb, watch_images.rb, compress_images.sh, setup_local_compression.sh and scripts/README.md. Check the TinyPNG resize reply format against the public reference at https://tinypng.com/developers/reference (one GET). Test repeated compression, failed download, failed resize, file names with spaces, a save during compression, and a .env with several other keys, no trailing newline and special characters in the key.', i) }
  },
])
const done = groups.filter(Boolean)
phase('Review')
const review = await agent(`Review the code quality of the changed local tools: scripts/edit_server.py, bin/serve, scripts/split_lesson_titles.py, scripts/migrate_to_github_io.sh, scripts/migrate_to_github_io_simple.sh, scripts/compress_images.rb, scripts/watch_images.rb, scripts/compress_images.sh, scripts/setup_local_compression.sh and the tests work/site-fixes/test_*edit_server.py, test_split_titles.py, test_compress_ruby.rb, test_compress_shell.sh. The diffs are in the implementers' records 13a to 13d in ${OUT}. Report at most 8 findings about the changed lines: naming, clarity, comments that do not match the code, unneeded code. Leave out lines that did not change. Reports of the earlier agents: ${JSON.stringify(done)}
${common('13h-review-clarity')}`, { label: 'review:clarity', phase: 'Review', agentType: 'reviewer-taste', schema: VER })
return { groups: done, review }