#!/usr/bin/env bash
set -euo pipefail

allowed_path() {
    case "$1" in
        .gitignore|*/.gitignore|AGENTS.md|README.md|pyproject.toml|uv.lock|git_push_all.sh|.agents/*|abti/*|agents/*|benchmark/*|catalog/*|datasets/*|docs/*|env/*|gca/*|games/*|harnesses/*|src/*|tests/*|tools/*|scripts/*|official_kaggle_gga/*) return 0 ;;
        *) return 1 ;;
    esac
}

check_outgoing_history() {
    local upstream commit path
    upstream=$(git rev-parse --abbrev-ref --symbolic-full-name '@{u}')
    while IFS= read -r commit; do
        while IFS= read -r path; do
            if ! allowed_path "$path"; then
                printf 'Refusing to push: outgoing commit %s contains disallowed path: %s\n' "$commit" "$path" >&2
                return 1
            fi
        done < <(git diff-tree --root --no-commit-id --name-only -r "$commit")
    done < <(git rev-list --reverse "$upstream..HEAD")
}

# A push sends all commits beyond the upstream, including blobs later deleted
# from the tip, so validate existing outgoing history before making a commit.
check_outgoing_history

# Stage all repository project content accepted by allowed_path().
stage_paths=()
for path in .gitignore AGENTS.md README.md pyproject.toml uv.lock git_push_all.sh \
            .agents abti agents benchmark catalog datasets docs env gca games harnesses src tests tools scripts; do
    if [[ -e "$path" ]] && ! git check-ignore -q -- "$path"; then
        stage_paths+=("$path")
    fi
done
if ((${#stage_paths[@]})); then
    git add -- "${stage_paths[@]}"
fi

# The official runtime checkout is intentionally gitignored. Stage its source
# and game assets explicitly, while leaving out the 1.1 GB local runtime kit,
# generated experiment records, and Python bytecode caches. The runtime kit
# contains files larger than GitHub's 100 MiB per-file limit.
if [[ -d official_kaggle_gga ]]; then
    official_stage_paths=()
    while IFS= read -r -d '' path; do
        official_stage_paths+=("$path")
    done < <(find official_kaggle_gga \
        -type d \( -path 'official_kaggle_gga/kit' \
                    -o -path 'official_kaggle_gga/data/experiments' \
                    -o -name '__pycache__' \) -prune -o \
        -type f ! -name '*.pyc' ! -name 'generalist-gaming-agent.zip' -print0)

    for path in "${official_stage_paths[@]}"; do
        size=$(stat -c '%s' -- "$path")
        if ((size >= 104857600)); then
            printf 'Refusing to stage official runtime file at or above GitHub\x27s 100 MiB limit: %s (%s bytes)\n' "$path" "$size" >&2
            exit 1
        fi
    done

    if ((${#official_stage_paths[@]})); then
        git add -f -- "${official_stage_paths[@]}"
    fi
fi

# Do not accidentally commit already-staged files outside the allowlist.
while IFS= read -r path; do
    if ! allowed_path "$path"; then
        printf 'Refusing to commit: staged path is outside the approved repository paths: %s\n' "$path" >&2
        exit 1
    fi
done < <(git diff --cached --name-only)

if ! git diff --cached --quiet; then
    git commit -m "update"
fi

# Include the new commit in the outgoing-history check before pushing.
check_outgoing_history
git push
