#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <git-revision>" >&2
  exit 2
fi

cd "$(git rev-parse --show-toplevel)"
rev=$(git rev-parse --verify --end-of-options "$1^{commit}")
tmp=$(mktemp -d docs/diagrams/.refresh.XXXXXX)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

"${PROJECTIONS_BIN:-projections}" show "$rev" -p index-architecture --definition-revision working-tree --theme dark --width 520 --fit --scale 2 --png "$tmp/index-architecture-dark.png" --trust
mv "$tmp/index-architecture-dark.png" "docs/diagrams/index-architecture-dark.png"
printf 'Rendered %s at %s\n' 'index-architecture' "$rev"
