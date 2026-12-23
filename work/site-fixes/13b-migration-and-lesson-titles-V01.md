---
task: site-fixes
chunk: 13b migration-and-lesson-titles
version: V01
description: Disable the two migration scripts and limit split_lesson_titles.py to chunks without a lesson_subtitle key
status: done
created: 2026-12-23 11:35:51 PST
started: 2026-12-23 11:35:51 PST
finished: 2026-12-23 11:37:00 PST
produced_by: workflow subagent (implementer), claude-sonnet-5-6; tools Bash; session, run and agent IDs not available
inputs:
  - work/site-fixes/13-contracts-V01.md sha256 784f934f3aa049b952f28d921d2c95029e08ad108dd576b19fa98334f2941ef8 commit 0a7ea62
  - the four listed scripts and documents at commit cca2280
method: |
  Read the contract and files, edited with a Python exact-string replacement, wrote the test, ran it on the working
  tree, on a copy of cca2280 and on mixed trees. Prompt text: the workflow task "Implement contract 13b"; the workflow
  script path is not available to this agent.
verification: test run by the implementer (below); no independent review
limits: |
  Not run against the real book data, and no Anthropic API call (the client is a local stub).
  A reply entry with a usable title and no "subtitle" key still stores lesson_subtitle null (unchanged behavior).
  A reply that is not valid JSON, or not a list, was not tested; a book file is only written after the reply is parsed.
  The anthropic package still has to be installed even when there is nothing to split (top-level import).
  An early test run wrote the ignored cache file scripts/__pycache__/split_lesson_titles.cpython-311.pyc; left in place.
supersedes: none
---

## VERDICT UP FRONT
Contract 13b items 1 to 4 are implemented. The test passes on the working tree and fails on cca2280.
Script and guide change: 35 changed lines (limit 50). Test file: 41 lines (limit 50).

## Test on the working tree
```
$ python3 work/site-fixes/test_split_titles.py 
No lesson titles need splitting.
Splitting 3 unique lesson titles with Haiku ...
WARNING: 2 titles missing from response:
  'E'
  'F'
  done.json: updated 0 chunks
  new.json: updated 1 chunks

Tokens: in=0 out=0  cost=$0.0000
PASS
exit 0
```
## Test on cca2280 (files from git show cca2280:<path> in /private/tmp/claude-501/s/897870615757/scratchpad/old13b)
```
$ python3 work/site-fixes/test_split_titles.py /private/tmp/claude-501/s/897870615757/scratchpad/old13b
ERROR: ANTHROPIC_API_KEY not found
exit 1
```
## Mixed trees, to show each later assertion fails on the old file
The old scripts were run only with every /Users/jnskm/Documents/Code path rewritten to a temporary folder.
Old simple script, everything else new:
```
  File "/Users/jnskm/Documents/Code/jnskm.github.io/work/site-fixes/test_split_titles.py", line 38, in <module>
    assert r.returncode == 1 and r.stderr.startswith("Disabled:") and not r.stdout, (name, r.returncode)
           ^^^^^^^^^^^^^^^^^
AssertionError: ('migrate_to_github_io_simple.sh', 0)
exit 1
```
Old full script (and old simple):
```
    assert r.returncode == 1 and r.stderr.startswith("Disabled:") and not r.stdout, (name, r.returncode)
           ^^^^^^^^^^^^^^^^^
AssertionError: ('migrate_to_github_io.sh', 1)
exit 1
```
Old guide only:
```
  File "/Users/jnskm/Documents/Code/jnskm.github.io/work/site-fixes/test_split_titles.py", line 40, in <module>
    assert re.search(r"migration is finished.*disabled", "".join((SRC / "MIGRATION_GUIDE.md").read_text().splitlines(True)[:6]))
AssertionError
exit 1
```
## Diff stat and diff
```
 MIGRATION_GUIDE.md                     |  2 ++
 scripts/migrate_to_github_io.sh        |  2 ++
 scripts/migrate_to_github_io_simple.sh |  2 ++
 scripts/split_lesson_titles.py         | 29 ++++++++++++++++++-----------
 4 files changed, 24 insertions(+), 11 deletions(-)
```
```diff
diff --git a/MIGRATION_GUIDE.md b/MIGRATION_GUIDE.md
index 8cc746a..8d13f0d 100644
--- a/MIGRATION_GUIDE.md
+++ b/MIGRATION_GUIDE.md
@@ -1,5 +1,7 @@
 # Migration Guide: jnskm.com → jnskm.github.io
 
+**The migration is finished and both migration scripts are disabled.** The text below is kept for reference.
+
 This guide will help you migrate all the new features (collections, layouts, scripts) from `jnskm.com` to `jnskm.github.io`.
 
 ## Quick Migration
diff --git a/scripts/migrate_to_github_io.sh b/scripts/migrate_to_github_io.sh
index 628d77b..09e049b 100755
--- a/scripts/migrate_to_github_io.sh
+++ b/scripts/migrate_to_github_io.sh
@@ -2,6 +2,8 @@
 # Script to migrate all new features from jnskm.com to jnskm.github.io
 # This will copy collections, layouts, pages, scripts, and configurations
 
+echo "Disabled: the migration to jnskm.github.io is finished and running this again would overwrite current files." >&2
+exit 1
 set -e  # Exit on error
 
 SOURCE_DIR="/Users/jnskm/Documents/Code/jnskm.com"
diff --git a/scripts/migrate_to_github_io_simple.sh b/scripts/migrate_to_github_io_simple.sh
index 9320773..3a07f61 100755
--- a/scripts/migrate_to_github_io_simple.sh
+++ b/scripts/migrate_to_github_io_simple.sh
@@ -2,6 +2,8 @@
 # Simple migration script to copy features from jnskm.com to jnskm.github.io
 # This preserves existing files and creates backups
 
+echo "Disabled: the migration to jnskm.github.io is finished and running this again would overwrite current files." >&2
+exit 1
 set -e
 
 SOURCE_DIR="/Users/jnskm/Documents/Code/jnskm.com"
diff --git a/scripts/split_lesson_titles.py b/scripts/split_lesson_titles.py
index 557d3d4..7628938 100644
--- a/scripts/split_lesson_titles.py
+++ b/scripts/split_lesson_titles.py
@@ -83,12 +83,7 @@ def _extract_json_array(raw: str) -> str:
 
 def main():
     load_env()
-    api_key = os.environ.get("ANTHROPIC_API_KEY")
-    if not api_key:
-        print("ERROR: ANTHROPIC_API_KEY not found", file=sys.stderr)
-        sys.exit(1)
-
-    # Collect all unique lesson titles across all book JSONs
+    # Collect unique titles of chunks that have no lesson_subtitle key yet
     unique_titles: set[str] = set()
     book_files = sorted(LIBRARY_DIR.glob("*.json"))
     for p in book_files:
@@ -96,8 +91,15 @@ def main():
             data = json.load(f)
         for c in data["chunks"]:
             t = c.get("lesson_title")
-            if t:
+            if t and "lesson_subtitle" not in c:
                 unique_titles.add(t)
+    if not unique_titles:
+        print("No lesson titles need splitting.")
+        return
+    api_key = os.environ.get("ANTHROPIC_API_KEY")
+    if not api_key:
+        print("ERROR: ANTHROPIC_API_KEY not found", file=sys.stderr)
+        sys.exit(1)
 
     titles = sorted(unique_titles)
     print(f"Splitting {len(titles)} unique lesson titles with Haiku ...")
@@ -133,7 +135,11 @@ def main():
             .strip()
         )
 
-    by_input = {normalize(s["input"]): s for s in splits}
+    by_input = {
+        normalize(s["input"]): s for s in splits
+        if isinstance(s, dict) and isinstance(s.get("input"), str)
+        and isinstance(s.get("title"), str) and s["title"].strip()
+    }
     missing = [t for t in titles if normalize(t) not in by_input]
     if missing:
         print(f"WARNING: {len(missing)} titles missing from response:")
@@ -147,13 +153,14 @@ def main():
         updated = 0
         for c in data["chunks"]:
             t = c.get("lesson_title")
-            if t and normalize(t) in by_input:
+            if t and "lesson_subtitle" not in c and normalize(t) in by_input:
                 split = by_input[normalize(t)]
                 c["lesson_title"] = split["title"]
                 c["lesson_subtitle"] = split.get("subtitle")
                 updated += 1
-        with open(p, "w") as f:
-            json.dump(data, f, indent=2, ensure_ascii=False)
+        if updated:
+            with open(p, "w") as f:
+                json.dump(data, f, indent=2, ensure_ascii=False)
         print(f"  {data['book_id']}: updated {updated} chunks")
 
     usage = response.usage
```
The test file is new and untracked: work/site-fixes/test_split_titles.py, sha256 40026003e5ce8b02f2793da5f8a8c13f4ffc7e7679c32f365e37634d0f98083e.
