#!/usr/bin/env bash
# Quick red-flag scan of a repository: current files, plus git history for
# secret-shaped strings. Every hit is a LEAD to read in context, not a finding,
# and a clean result proves nothing. Read-only: changes nothing.
#
# Secret-shaped strings are masked (first 4 characters only).
#
# Usage: bash quick_scan.sh <repo-path>
set -uo pipefail

REPO="${1:?usage: quick_scan.sh <repo-path>}"
cd "$REPO" || exit 2
IS_GIT=0; git rev-parse --git-dir >/dev/null 2>&1 && IS_GIT=1

# Search tracked files if this is a git repo (skips ignored files like .venv),
# otherwise all files. -I skips binaries.
search() {  # search <label> <extended-regex>
  local label="$1" pattern="$2" out
  if [[ $IS_GIT == 1 ]]; then
    out=$(git grep --untracked -nIE -- "$pattern" 2>/dev/null | cut -c1-200 | head -40)
  else
    out=$(grep -rnIE --exclude-dir={.git,node_modules,.venv,venv,__pycache__} -- "$pattern" . 2>/dev/null | cut -c1-200 | head -40)
  fi
  if [[ -n "$out" ]]; then
    printf '\n== %s ==\n%s\n' "$label" "$out"
  fi
}

SECRETS='(AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|xox[abposr]-[A-Za-z0-9-]{10,}|hooks\.slack\.com/services/[A-Za-z0-9/]+|sk-[A-Za-z0-9_-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(password|passwd|secret|api[_-]?key|token)[[:space:]]*[:=][[:space:]]*["'"'"'][^"'"'"'[:space:]]{8,})'
# Secrets are never printed in full: keep the first 4 characters of each match.
mask_match() { sed -E 's/^(.{4}).*/\1…(masked)/'; }

echo "Quick scan of $(pwd)"
if [[ $IS_GIT == 1 ]]; then
  echo "Branches: $(git branch -a --format='%(refname:short)' | tr '\n' ' ')"
  echo "Default (origin/HEAD): $(git symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null || echo unknown)"
  echo "Commit authors:"; git log --all --format='  %an <%ae>' | sort -u
fi

# Secret-shaped strings (current files)
if [[ $IS_GIT == 1 ]]; then
  cur=$(git grep --untracked -noiIE -- "$SECRETS" 2>/dev/null | head -40)
else
  cur=$(grep -rnoiIE --exclude-dir={.git,node_modules,.venv,venv,__pycache__} -- "$SECRETS" . 2>/dev/null | head -40)
fi
if [[ -n "$cur" ]]; then
  printf '\n== Secret-shaped strings (check whether real or placeholder; masked) ==\n'
  # file:line:match -> file:line: first 4 chars of the match
  while IFS= read -r l; do
    loc="${l%%:*}"; rest="${l#*:}"; num="${rest%%:*}"; m="${rest#*:}"
    printf '%s:%s: %s\n' "$loc" "$num" "$(printf '%s' "$m" | mask_match)"
  done <<< "$cur"
fi
if [[ $IS_GIT == 1 ]]; then
  files=$(git ls-files | grep -E '(^|/)(\.env(\..*)?|.*\.pem|.*\.key|id_rsa|credentials(\.json)?|.*\.p12)$' | grep -vE '\.env\.example$')
  [[ -n "$files" ]] && printf '\n== Committed env / key files ==\n%s\n' "$files"
  past=$(git log --all --name-only --format= 2>/dev/null | sort -u | grep -E '(^|/)(\.env(\..*)?|.*\.pem|.*\.key|id_rsa|credentials(\.json)?|.*\.p12)$' | grep -vE '\.env\.example$')
  [[ -n "$past" ]] && printf '\n== Env / key files that were committed at some point (check history) ==\n%s\n' "$past"
  hist=$(git log --all -p --no-color 2>/dev/null | grep -E '^\+' | grep -oiE "$SECRETS" | sort -u | head -40 | mask_match)
  if [[ -n "$hist" ]]; then
    printf '\n== Secret-shaped strings anywhere in git history (incl. deleted; masked) ==\n'
    echo "(To find the commit: git log --all --oneline -S \"<first 4 chars>\". Then read it in context to tell a real secret from a placeholder.)"
    printf '%s\n' "$hist"
  fi
fi

# Running or interpreting input
search "eval / exec / dynamic code" '(^|[^.[:alnum:]_])(eval|exec|compile)\(|new Function\('
search "Shell commands (check how they're built)" 'shell[[:space:]]*=[[:space:]]*True|os\.system\(|os\.popen\(|child_process|execSync\(|\bexec\(`|subprocess\.(run|call|Popen|check_output)\('
search "Unsafe deserialization" 'pickle\.loads?\(|marshal\.loads?\(|shelve\.open|yaml\.load\(|yaml\.unsafe_load|Loader=yaml\.(Full|Unsafe)?Loader|jsonpickle|torch\.load\('
search "SQL built from strings" '(execute|executemany|raw|query)\([[:space:]]*f["'"'"']|(SELECT|INSERT|UPDATE|DELETE)[^;]*["'"'"'][[:space:]]*(\+|%)[[:space:]]'
search "Archive extraction" 'extractall\(|ZipFile\(|tarfile\.open|unzip |tar -?x'
search "TLS verification off / plain http" 'verify[[:space:]]*=[[:space:]]*False|rejectUnauthorized[[:space:]]*:[[:space:]]*false|--insecure|curl[^|]* -k |http://[^/[:space:]"'"'"']+'
search "Pipe-to-shell installs" 'curl[^|]*\|[[:space:]]*(sudo[[:space:]]+)?(ba|z)?sh|wget[^|]*\|[[:space:]]*(ba)?sh'
search "Debug mode / open binding / permissive CORS" 'debug[[:space:]]*=[[:space:]]*True|DEBUG[[:space:]]*=[[:space:]]*True|0\.0\.0\.0|Access-Control-Allow-Origin.*\*|cors\(\)'
search "Raw HTML insertion" 'innerHTML|dangerouslySetInnerHTML|\|[[:space:]]*safe|Markup\(|v-html'
search "World-writable permissions" 'chmod[[:space:]]+(-R[[:space:]]+)?777|0o?777'
search "Unpinned / risky dependency specs" ':latest|git\+https?://|@(main|master)\b|"\*"|>=[[:space:]]*[0-9]'

# CI. Lines are filtered so that already-fixed code isn't reported again:
# comment lines are dropped, and so are untrusted values assigned to an
# UPPER_CASE environment variable (the safe pattern: env: TITLE: ${{ ... }}).
ci_search() {  # ci_search <label> <regex> [extra-drop-regex]
  local label="$1" pattern="$2" drop="${3:-^$}" out
  out=$(grep -rnIE -- "$pattern" .github/workflows 2>/dev/null \
        | grep -vE '^[^:]+:[0-9]+:[[:space:]]*#' \
        | grep -vE "$drop" | cut -c1-200 | head -40)
  [[ -n "$out" ]] && printf '\n== %s ==\n%s\n' "$label" "$out"
}
if [[ -d .github/workflows ]]; then
  ci_search "CI: risky triggers" '(^|[^#]*[[:space:]:\[,])(pull_request_target|workflow_run)'
  ci_search "CI: untrusted values outside env:" '\$\{\{[[:space:]]*github\.event\.(issue|pull_request|comment|review|head_commit|commits)' \
    '^[^:]+:[0-9]+:[[:space:]]*[A-Z][A-Z0-9_]*:[[:space:]]*["'"'"']?\$\{\{'
  ci_search "CI: actions not pinned to a full SHA" 'uses:[[:space:]]*[^@[:space:]]+@([^0-9a-f[:space:]]|[0-9a-f]{0,39}([^0-9a-f]|$))'
  for wf in .github/workflows/*.y*ml; do
    grep -q 'permissions:' "$wf" || printf '\n== CI: no permissions block ==\n%s\n' "$wf"
  done
fi

# Containers
search "Containers: privilege" 'privileged:[[:space:]]*true|runAsUser:[[:space:]]*0|hostPath|docker\.sock|^USER[[:space:]]+root'
search "Missing timeouts? (requests calls; check each has timeout=)" 'requests\.(get|post|put|delete|patch|head)\('

echo
echo "Done. Read each hit in context; also read the code itself."
