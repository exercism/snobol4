#!/usr/bin/env bash

# Synopsis:
# Copy the master files in shared/ into every practice exercise, so that each
# exercise carries identical copies (for example lib/inhale.sno).
# Edit a file in shared/, run this script, then commit shared/ and the copies together.

# Example:
# ./bin/sync-shared.sh          # copy the files that differ
# ./bin/sync-shared.sh --check  # change nothing; exit 1 if any copy differs

cd "$(dirname "$0")/.." || exit 1
check=false
[[ $1 == --check ]] && check=true
status=0

for dir in exercises/practice/*/; do
    while IFS= read -r -d '' src; do
        rel=${src#shared/}
        dest="${dir}${rel}"
        cmp -s "$src" "$dest" && continue
        if $check; then
            echo "differs: ${dest}"
            status=1
        else
            mkdir -p "$(dirname "$dest")"
            cp "$src" "$dest"
            echo "synced: ${dest}"
        fi
    done < <(find shared -type f -print0 | sort -z)
done

exit $status
