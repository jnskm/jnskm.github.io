---
task: site-fixes
chunk: "13d shell-compression"
version: V01
description: Contract 13d fixes to compress_images.sh, setup_local_compression.sh and scripts/README.md, with a shell test
status: done
created: "2026-12-23 11:35:50 PST"
started: "2026-12-23 11:35:50 PST"
finished: "2026-12-23 11:37:01 PST"
produced_by: workflow subagent (Implementer), claude-sonnet-5-6; tools Bash, StructuredOutput; workflow run ID and agent ID not available
inputs:
  - {file: scripts/compress_images.sh, sha256: 8c74bdafd1159ec286fda345fb6cc72cd571ab22094f4c0836e881223b8c6b8c, commit: cca2280}
  - {file: scripts/setup_local_compression.sh, sha256: e29c739cd0506b64844e26e18f5a85a1dfe6d4952a5d0e04fcf023eceaecd941, commit: cca2280}
  - {file: scripts/README.md, sha256: 34ddba4be424a803e528ef20ed0b319d200641cdc65ca9d7f39d2be6289ad654, commit: cca2280}
  - {file: work/site-fixes/13-contracts-V01.md, sha256: 784f934f3aa049b952f28d921d2c95029e08ad108dd576b19fa98334f2941ef8, commit: 0a7ea62}
method: Read the contract, the three scripts and the matching review finding (A8). Edited with a Python replace script. Ran the test against the working tree, against cca2280, and against cca2280 with only line 86 fixed.
verification: self-tested by the Implementer with a mock curl under /bin/bash 3.2.57; not yet reviewed by another agent
limits: api.tinify.com not called; the real response format was not checked. The git hook was read, not run. An interrupted download can leave a .backup.download file. Uppercase extensions are still skipped, as before.
supersedes: none
---

## VERDICT UP FRONT
All four items of contract 13d are implemented. 35 changed lines in the listed scripts; test file 36 lines. The test passes 11/11 on the working tree and fails 10/11 on cca2280. Three related statements outside the contract are still false (see Findings).

## Evidence

Test on the working tree (`/bin/bash work/site-fixes/test_compress_shell.sh`):
```
PASS parses
PASS empty-folder
PASS failed-download-keeps-image
PASS failed-shrink-keeps-backup
PASS file-argument-replaces-image
PASS backup-not-overwritten
PASS no-argument-run
PASS env-other-lines-kept
PASS no-hook-no-claim
PASS hook-claim
PASS readme-no-env-overwrite
failures: 0
exit=0
```
Test on cca2280 (`git show cca2280:<path>` into a scratch folder, passed as argument):
```
/private/tmp/claude-501/s/897870615757/scratchpad/rec.soYm4a/compress_images.sh: line 86: syntax error near unexpected token `2'
/private/tmp/claude-501/s/897870615757/scratchpad/rec.soYm4a/compress_images.sh: line 86: `  image_files=("$books_dir"/*.{jpg,jpeg,png,webp} 2>/dev/null)'
/private/tmp/claude-501/s/897870615757/scratchpad/rec.soYm4a/compress_images.sh: line 105: syntax error near unexpected token `fi'
/private/tmp/claude-501/s/897870615757/scratchpad/rec.soYm4a/compress_images.sh: line 105: `fi'
FAIL parses
FAIL empty-folder
FAIL failed-download-keeps-image
cat: /private/tmp/claude-501/s/897870615757/scratchpad/t13d.0bDe25/p/assets/images/books/a.jpg.backup: No such file or directory
FAIL failed-shrink-keeps-backup
FAIL file-argument-replaces-image
cat: /private/tmp/claude-501/s/897870615757/scratchpad/t13d.0bDe25/p/assets/images/books/a.jpg.2.backup: No such file or directory
FAIL backup-not-overwritten
FAIL no-argument-run
FAIL env-other-lines-kept
FAIL no-hook-no-claim
PASS hook-claim
FAIL readme-no-env-overwrite
failures: 10
exit=1
```
On cca2280 the line 86 syntax error stops the whole script, so most compression checks fail for that one reason.
Third run, cca2280 with only line 86 fixed, to show the download, backup, setup and README checks fail on their own:
```
PASS parses
PASS empty-folder
FAIL failed-download-keeps-image
cat: /private/tmp/claude-501/s/897870615757/scratchpad/t13d.Iqy7sI/p/assets/images/books/a.jpg.backup: No such file or directory
FAIL failed-shrink-keeps-backup
PASS file-argument-replaces-image
FAIL backup-not-overwritten
PASS no-argument-run
FAIL env-other-lines-kept
FAIL no-hook-no-claim
PASS hook-claim
FAIL readme-no-env-overwrite
failures: 6
exit=1
```
`git diff --stat`:
```
 scripts/README.md                  |  2 +-
 scripts/compress_images.sh         | 16 +++++++++++-----
 scripts/setup_local_compression.sh | 17 +++++++----------
 3 files changed, 19 insertions(+), 16 deletions(-)
```

## Findings outside the contract (reported, not fixed)
- .git/hooks/pre-commit runs 'source .env' without exporting, then calls 'ruby scripts/compress_images.rb' with output discarded. Read from the hook file, not run: a key stored only in .env as TINYPNG_API_KEY=... does not reach ruby. The setup script writes that form and prints 'source .env', which also does not export. So the 'images will be automatically compressed' message is false for a .env-only key.
- scripts/README.md 'Backup Files' says .backup files are ignored by git; .gitignore has no such entry (git check-ignore assets/images/books/a.jpg.backup matches nothing). Not changed.
- scripts/README.md Option 1 says the pre-commit hook 'is already installed'; hooks are not in git, so a clone does not have it. Not changed.

## Final diff
```diff
diff --git a/scripts/README.md b/scripts/README.md
index 4556c20..bf2b654 100644
--- a/scripts/README.md
+++ b/scripts/README.md
@@ -67,7 +67,7 @@ kill <process-id>
    
    Or add it to a `.env` file in the project root:
    ```bash
-   echo "TINYPNG_API_KEY=your-api-key-here" > .env
+   printf '\nTINYPNG_API_KEY=your-api-key-here\n' >> .env
    source .env
    ```
 
diff --git a/scripts/compress_images.sh b/scripts/compress_images.sh
index aedb304..8f899a0 100755
--- a/scripts/compress_images.sh
+++ b/scripts/compress_images.sh
@@ -26,7 +26,11 @@ compress_image() {
   
   # Create backup
   backup_path="${image_path}.backup"
-  cp "$image_path" "$backup_path"
+  n=1
+  while [ -e "$backup_path" ] && ! cmp -s "$image_path" "$backup_path"; do
+    n=$((n + 1)); backup_path="${image_path}.${n}.backup"
+  done
+  cp "$image_path" "$backup_path" || return 1
   
   # Compress using TinyPNG API
   response=$(curl -s -w "\n%{http_code}" \
@@ -43,7 +47,10 @@ compress_image() {
     
     if [ -n "$output_url" ]; then
       # Download compressed image
-      curl -s --user "api:$TINYPNG_API_KEY" "$output_url" -o "$image_path"
+      tmp="${backup_path}.download"
+      code=$(curl -s -w '%{http_code}' --user "api:$TINYPNG_API_KEY" "$output_url" -o "$tmp") &&
+        [ "$code" = 200 ] && [ -s "$tmp" ] && mv "$tmp" "$image_path" ||
+        { echo "  ✗ Error: download failed; image not changed"; rm -f "$tmp"; return 1; }
       
       # Calculate savings
       original_size=$(stat -f%z "$backup_path" 2>/dev/null || stat -c%s "$backup_path" 2>/dev/null)
@@ -56,13 +63,11 @@ compress_image() {
       return 0
     else
       echo "  ✗ Error: Could not extract output URL from response"
-      mv "$backup_path" "$image_path"
       return 1
     fi
   else
     echo "  ✗ Error compressing image: HTTP $http_code"
     echo "  Response: $body"
-    mv "$backup_path" "$image_path"
     return 1
   fi
 }
@@ -83,7 +88,8 @@ else
     exit 1
   fi
   
-  image_files=("$books_dir"/*.{jpg,jpeg,png,webp} 2>/dev/null)
+  shopt -s nullglob
+  image_files=("$books_dir"/*.{jpg,jpeg,png,webp})
   
   if [ ${#image_files[@]} -eq 0 ] || [ ! -f "${image_files[0]}" ]; then
     echo "No images found in $books_dir"
diff --git a/scripts/setup_local_compression.sh b/scripts/setup_local_compression.sh
index d3ba82c..09393ee 100755
--- a/scripts/setup_local_compression.sh
+++ b/scripts/setup_local_compression.sh
@@ -17,7 +17,10 @@ if [ -z "$TINYPNG_API_KEY" ]; then
   fi
   
   # Add to .env file
-  echo "TINYPNG_API_KEY=$api_key" > .env
+  touch .env && new_env=$(mktemp) || exit 1
+  KEY="$api_key" awk '/^[[:space:]]*(export[[:space:]]+)?TINYPNG_API_KEY=/ { $0 = substr($0, 1, index($0, "=")) ENVIRON["KEY"]; found = 1 } { print }
+    END { if (!found) print "TINYPNG_API_KEY=" ENVIRON["KEY"] }' .env > "$new_env" && cat "$new_env" > .env || exit 1
+  rm -f "$new_env"
   echo ""
   echo "✅ API key saved to .env file"
   echo ""
@@ -31,20 +34,14 @@ else
 fi
 
 # Check if pre-commit hook is installed
-if [ -f .git/hooks/pre-commit ]; then
+if [ -x .git/hooks/pre-commit ]; then
   echo "✅ Git pre-commit hook is installed"
   echo "   Images will be automatically compressed when you commit"
 else
-  echo "⚠️  Git pre-commit hook not found"
-  echo "   Run: cp scripts/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit"
+  echo "⚠️  Git pre-commit hook not installed; images are not compressed on commit"
+  echo "   Compress manually: ruby scripts/compress_images.rb"
 fi
 
 echo ""
 echo "Setup complete!"
-echo ""
-echo "Automatic compression is now enabled:"
-echo "  - Images will be compressed automatically when you commit them"
-echo "  - No manual steps needed!"
-echo ""
-echo "To test, add an image to assets/images/books/ and commit it."
 
```

## Test file (new, untracked; sha256 48194d450775757bdea0d3063b2869064532be76f69ac8cc2ac058804429b3bc)
```bash
#!/bin/bash
# Usage: /bin/bash test_compress_shell.sh [scripts_dir]. Runs in a temp folder with a mock curl.
src=$(cd "${1:-$(dirname "$0")/../../scripts}" && pwd) || exit 1
T=$(mktemp -d "${TMPDIR:-/tmp}/t13d.XXXXXX") || exit 1
mkdir -p "$T/bin" "$T/p/scripts" "$T/p/assets/images/books" "$T/s/.git/hooks" || exit 1
cp "$src/compress_images.sh" "$T/p/scripts/" || exit 1
cat > "$T/bin/curl" <<'MOCK'
#!/bin/bash
o=; w=; while [ $# -gt 0 ]; do case $1 in -o) o=$2; shift;; -w) w=1; shift;; esac; shift; done
if [ -z "$o" ]; then [ "$MODE" = shrinkfail ] && { printf 'no\n401'; exit; }; printf '{"url":"http://mock/o"}\n201'; exit; fi
c=200; b=small; [ "$MODE" = dlfail ] && { c=500; b=ERR; }
echo $b > "$o"; [ -z "$w" ] || printf $c
MOCK
chmod +x "$T/bin/curl"; export PATH="$T/bin:$PATH" TINYPNG_API_KEY=dummy
fails=0; check() { if eval "$2"; then echo "PASS $1"; else echo "FAIL $1"; fails=$((fails+1)); fi; }
run() { MODE=$1; export MODE; shift; out=$(/bin/bash "$T/p/scripts/compress_images.sh" "$@" 2>&1); rc=$?; }
img="$T/p/assets/images/books/a.jpg"
check parses '/bin/bash -n "$src/compress_images.sh"'
run ok; check empty-folder '[ $rc = 0 ] && [[ $out == "No images found"* ]]'
echo original > "$img"; run dlfail "$img"
check failed-download-keeps-image '[ $rc != 0 ] && [ "$(cat "$img")" = original ]'
run shrinkfail "$img"; check failed-shrink-keeps-backup '[ "$(cat "$img.backup")" = original ]'
echo older > "$img.backup"; run ok "$img"
check file-argument-replaces-image '[ $rc = 0 ] && [ "$(cat "$img")" = small ]'
check backup-not-overwritten '[ "$(cat "$img.backup")" = older ] && [ "$(cat "$img.2.backup")" = original ]'
echo original > "$img"; run ok; check no-argument-run '[ "$(cat "$img")" = small ]'
cd "$T/s" || exit 1
printf 'A=1\nexport TINYPNG_API_KEY=old\n\nB=2\n' > .env
printf 'A=1\nexport TINYPNG_API_KEY=new&key\n\nB=2\n' > want
out=$(echo 'new&key' | env -u TINYPNG_API_KEY /bin/bash "$src/setup_local_compression.sh")
check env-other-lines-kept 'cmp -s .env want'
check no-hook-no-claim '[[ $out != *scripts/pre-commit* && $out != *"automatically"* ]]'
touch .git/hooks/pre-commit; chmod +x .git/hooks/pre-commit
out=$(/bin/bash "$src/setup_local_compression.sh"); check hook-claim '[[ $out == *"automatically compressed"* ]]'
check readme-no-env-overwrite '! grep -Eq "(^|[^>])>[[:space:]]*\.env" "$src/README.md"'
rm -rf "$T"; echo "failures: $fails"; [ $fails = 0 ]
```
