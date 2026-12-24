# usage, from the repository root: /bin/bash work/site-fixes/build.sh OUTDIR production|development
# Builds the working tree with the Ruby in .ruby-version and the gems in Gemfile.lock.
set -euo pipefail
O=$1; mkdir -p "$O.src"
rsync -a --delete --exclude .git --exclude _site --exclude .jekyll-cache --exclude work --exclude .claude --exclude .env --exclude .env.local ./ "$O.src/"
export PATH="$HOME/.frum/versions/$(cat .ruby-version)/bin:$PATH" BUNDLE_FROZEN=true
(cd "$O.src" && JEKYLL_ENV=$2 bundle exec jekyll build -q -d "$O")
