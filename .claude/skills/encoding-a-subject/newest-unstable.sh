#!/usr/bin/env bash
# Print the tag of the newest unstable release of l4 on the prerelease shelf, legalese/prereleases.
#
#   newest-unstable.sh [RELEASES_JSON]
#
# RELEASES_JSON is a file (or - for standard input) with what `gh api repos/legalese/prereleases/releases --paginate` prints.
# With --paginate that is several JSON arrays one after the other, one for each page, and this reads them all.
# It chooses by publication date: the latest `published_at` among the releases that are not drafts and whose tag starts with
# `unstable-`. Not by the name, because two tags of one day sort by their commit hash; and not by the order of the list,
# because the API lists releases by the date of their commit.
#
# stdout: the tag, and nothing else. The tag, its publication date and how many releases it was chosen from go to stderr.
# Exit status: 0 a tag was printed; 1 there is no such release, or the file is not JSON; 2 the script could not run.
# It needs jq. It is run by the workflows, not by contributors.
set -u -o pipefail

command -v jq >/dev/null 2>&1 || { echo "newest-unstable.sh: jq is not installed" >&2; exit 2; }
source="${1:--}"
[ "$source" = - ] || [ -f "$source" ] || { echo "newest-unstable.sh: there is no file $source" >&2; exit 2; }
if [ "$source" = - ]; then set --; else set -- "$source"; fi # jq reads standard input when it is given no file

# Slurp every top-level value, then take every object that is a release (it has a tag and a publication date) wherever it
# is, so that one array, several arrays, and an array of arrays all give the same answer.
chosen="$(jq -rs '
  [.. | objects | select(has("tag_name") and has("published_at"))
      | select(.draft != true and .published_at != null and (.tag_name | type == "string" and startswith("unstable-")))] as $all
  | if ($all | length) == 0 then empty
    else ($all | max_by(.published_at)) as $r | "\($r.tag_name)\t\($r.published_at)\t\($all | length)" end
' "$@")" || { echo "newest-unstable.sh: $source is not JSON" >&2; exit 1; }

[ -n "$chosen" ] || { echo "newest-unstable.sh: no published release with a tag that starts with unstable- in $source" >&2; exit 1; }
IFS=$'\t' read -r tag published count <<< "$chosen"
echo "newest-unstable.sh: $tag, published $published, the latest of $count unstable releases" >&2
echo "$tag"
