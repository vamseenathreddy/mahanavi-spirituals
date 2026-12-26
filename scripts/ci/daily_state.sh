#!/usr/bin/env bash
# The daily animations' own "posted today" record, kept on a branch of this repo so no other job can overwrite it.
#   daily_state.sh pull | push
set -eu
file=data/daily_anim_state.json
branch=daily-anim-state
mkdir -p data
if [ "$1" = pull ]; then
  # A missing branch is the first run. Any other failure stops here: without the record a video could post twice.
  if [ -n "$(git ls-remote --heads origin "$branch")" ]; then
    git fetch --quiet --depth=1 origin "refs/heads/$branch"
    git show FETCH_HEAD:state.json > "$file"
  fi
else
  [ -f "$file" ] || exit 0
  tree=$( (printf '100644 blob %s\tstate.json\n' "$(git hash-object -w "$file")") | git mktree )
  sha=$(git -c user.name=ci -c user.email=ci@users.noreply.github.com commit-tree "$tree" -m "daily animation state")
  git push --quiet --force origin "$sha:refs/heads/$branch"
fi
