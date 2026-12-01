# Copied for reference: fills the PENDING header fields of chunks 03-09 after workflow wf_2127d054-214.
# Correction applied after the first run: the prompt is the 2nd user entry of each transcript
# ("[Workflow harness — computed task] ..."), not the 1st (the relayed user request). The 1st run
# wrote the 1st entry; a second inline pass replaced each prompt block with the 2nd entry.
#!/usr/bin/env python3
"""Fill PENDING header fields in chunk 03-09 files from the workflow journal and agent transcripts,
and copy each transcript, gzipped, next to its chunk file."""
import gzip, hashlib, json, os, sys

RUN = "wf_2127d054-214"
D = os.path.expanduser("~/.claude/projects/-Users-jnskm-Documents-Code-jnskm-github-io/"
                       "e7c9615d-233a-44d4-995e-a8083f7db05d/subagents/workflows/" + RUN)
W = "/Users/jnskm/Documents/Code/jnskm.github.io/work/dependabot-addressable"
FILES = {
    "reach:idna-display": "03-reach-idna-display-V01",
    "reach:normalize-path": "04-reach-normalize-path-V01",
    "reach:template-match": "05-reach-template-match-V01",
    "verify:idna-display": "06-verify-idna-display-V01",
    "verify:normalize-path": "07-verify-normalize-path-V01",
    "verify:template-match": "08-verify-template-match-V01",
    "pages-build": "09-pages-build-V01",
}

labels = {}
for line in open(os.path.join(D, "journal.jsonl")):
    e = json.loads(line)
    if e["type"] == "started":
        labels[e["label"]] = e["agentId"]


def first_user_text(path):
    for line in open(path):
        e = json.loads(line)
        if e.get("type") != "user":
            continue
        c = e["message"]["content"]
        if isinstance(c, str):
            return c
        return "\n".join(b.get("text", "") for b in c if b.get("type") == "text")
    raise SystemExit(f"no user message in {path}")


for label, stem in FILES.items():
    aid = labels[label]
    src = os.path.join(D, f"agent-{aid}.jsonl")
    meta = json.load(open(os.path.join(D, f"agent-{aid}.meta.json")))
    assert meta["description"] == label, (label, meta["description"])
    prompt = first_user_text(src)
    gz = f"{stem}-transcript.jsonl.gz"
    with open(src, "rb") as fi, gzip.open(os.path.join(W, gz), "wb") as fo:
        fo.write(fi.read())
    gz_bytes = open(os.path.join(W, gz), "rb").read()
    sha = hashlib.sha256(gz_bytes).hexdigest()
    md = os.path.join(W, stem + ".md")
    s = open(md).read()
    assert s.count("PENDING") == 4, (md, s.count("PENDING"))
    s = s.replace("  workflow_run_id: PENDING", f"  workflow_run_id: {RUN}", 1)
    s = s.replace("  agent_id: PENDING", f"  agent_id: {aid}", 1)
    s = s.replace(
        "  transcript: PENDING",
        "  transcript:\n"
        f"    file: work/dependabot-addressable/{gz}\n"
        f"    sha256: {sha}\n"
        f"    size_bytes: {len(gz_bytes)}\n"
        "    made_by: gzip of the original subagent transcript, by the main session after the run\n"
        f"    original: ~/.claude/projects/-Users-jnskm-Documents-Code-jnskm-github-io/e7c9615d-233a-44d4-995e-a8083f7db05d/subagents/workflows/{RUN}/agent-{aid}.jsonl\n"
        "    committed: no (work/**/*.jsonl.gz is in .gitignore)",
        1,
    )
    block = "\n".join(("    " + l) if l else "" for l in prompt.split("\n"))
    s = s.replace("  prompt: PENDING", "  prompt: |\n" + block, 1)
    open(md, "w").write(s)
    print(f"{stem}: agent {aid}, prompt {len(prompt)} chars, transcript gz {len(gz_bytes)} bytes")
