# usage, from the repository root: /bin/bash work/site-fixes/build.sh OUTDIR production|development
# Builds the working tree without Bundler (local Ruby 3.1.2 cannot install the locked public_suffix 7.0.5).
set -euo pipefail
O=$1; mkdir -p "$O.src"
rsync -a --delete --exclude .git --exclude Gemfile --exclude Gemfile.lock --exclude _site --exclude .jekyll-cache --exclude work --exclude .claude --exclude .env --exclude .env.local ./ "$O.src/"
(cd "$O.src" && JEKYLL_ENV=$2 jekyll build -q -d "$O")
