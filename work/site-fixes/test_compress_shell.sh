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
c=200; b=small; [ "$MODE" = resave ] && echo newer > "$IMG"; [ "$MODE" = dlfail ] && { c=500; b=ERR; }
echo $b > "$o"; [ -z "$w" ] || printf $c
[ "$MODE" != cut ] || exit 18
MOCK
chmod +x "$T/bin/curl"; export PATH="$T/bin:$PATH" TINYPNG_API_KEY=dummy
fails=0; check() { if eval "$2"; then echo "PASS $1"; else echo "FAIL $1"; fails=$((fails+1)); fi; }
run() { MODE=$1; export MODE; shift; out=$(/bin/bash "$T/p/scripts/compress_images.sh" "$@" 2>&1); rc=$?; }
img="$T/p/assets/images/books/a.jpg"
check parses '/bin/bash -n "$src/compress_images.sh"'
run ok; check empty-folder '[ $rc = 0 ] && [[ $out == "No images found"* ]]'
echo original > "$img"; run dlfail "$img"
check failed-download-keeps-image '[ $rc != 0 ] && [ "$(cat "$img")" = original ]'
run cut "$img"; check cut-download-keeps-image '[ $rc != 0 ] && [ "$(cat "$img")" = original ]'
run shrinkfail "$img"; check failed-shrink-keeps-backup '[ "$(cat "$img.backup")" = original ]'
echo older > "$img.backup"; run ok "$img"
check file-argument-replaces-image '[ $rc = 0 ] && [ "$(cat "$img")" = small ]'
check backup-not-overwritten '[ "$(cat "$img.backup")" = older ] && [ "$(cat "$img.2.backup")" = original ]'
echo original > "$img"; export IMG="$img"; run resave "$img"; check save-during-compression-kept '[ $rc != 0 ] && [ "$(cat "$img")" = newer ]'
echo original > "$img"; run ok; check no-argument-run '[ "$(cat "$img")" = small ]'
cd "$T/s" || exit 1
printf 'A=1\nexport TINYPNG_API_KEY=old\n\nB=2\n' > .env
printf 'A=1\n\nB=2\nexport TINYPNG_API_KEY=newkey\n' > want
out=$(echo 'newkey' | env -u TINYPNG_API_KEY /bin/bash "$src/setup_local_compression.sh")
check env-other-lines-kept 'cmp -s .env want'
check no-hook-no-claim '[[ $out != *scripts/pre-commit* && $out != *"automatically"* ]]'
echo 'bad key$' | env -u TINYPNG_API_KEY /bin/bash "$src/setup_local_compression.sh" >/dev/null
check bad-key-changes-nothing 'cmp -s .env want'
touch .git/hooks/pre-commit; chmod +x .git/hooks/pre-commit
out=$(/bin/bash "$src/setup_local_compression.sh"); check hook-claim '[[ $out == *"automatically compressed"* ]]'
check readme-no-env-overwrite '! grep -Eq "(^|[^>])>[[:space:]]*\.env" "$src/README.md"'
rm -rf "$T"; echo "failures: $fails"; [ $fails = 0 ]
