#!/bin/sh
set -eu

repo=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0
trap 'exit 1' HUP INT TERM

git clone -q --no-hardlinks "$repo" "$tmp/clone"
runner="$tmp/clone/evals/run.sh"
cp "$repo/evals/run.sh" "$runner"
saved="$tmp/clone/.git/ai-native-sdlc/perfil-evals"
mkdir -p "$tmp/bin" "${saved%/*}"
cat > "$tmp/bin/claude" <<'FAKE'
#!/bin/sh
printf '%s\n' "${CLAUDE_CONFIG_DIR-}" >> "$calls"
FAKE
chmod +x "$tmp/bin/claude"
PATH="$tmp/bin:$PATH"
export PATH runner calls HOME
unset CLAUDE_CONFIG_DIR

profile() {
  hook="$1/skills/ai-native-sdlc/scripts/load-intent.sh"
  mkdir -p "${hook%/*}"
  printf '@AI-NATIVE-SDLC.md\n' > "$1/CLAUDE.md"
  printf '{"hook":"%s"}\n' "$hook" > "$1/settings.json"
  cat > "$hook" <<'FAKE'
printf '%s\n' "${CLAUDE_CONFIG_DIR-}" >> "$calls"
printf 'intent/a/intent.md\n'
FAKE
}

run() {
  status=0
  sh "$runner" </dev/null > "$tmp/out" 2> "$tmp/err" || status=$?
}

mentions() {
  grep -Fq -- "$1" "$tmp/err"
}

used() {
  # The fake sessions leave behavioral evals failing. Check that all eight ran
  # and that E6's fake hook ran with the same profile.
  [ "$status" -eq 1 ] &&
    [ "$(grep -Fxc -- "$1" "$calls")" -eq 9 ] &&
    [ "$(wc -l < "$calls")" -eq 9 ] &&
    grep -q '^PASS E6 ' "$tmp/out"
}

stopped() {
  [ "$status" -ne 0 ] && [ ! -s "$calls" ] && [ ! -s "$tmp/out" ]
}

passed=0
failed=0
skipped=0
check() {
  name=$1
  shift
  HOME="$tmp/$name"
  calls="$HOME/calls"
  mkdir "$HOME"
  : > "$calls"
  rm -f "$saved"
  if "$@"; then
    passed=$((passed + 1))
    printf 'PASS %s\n' "$name"
  else
    failed=$((failed + 1))
    printf 'FAIL %s\n' "$name"
    cat "$tmp/err" >&2
  fi
}

explicit() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  printf '%s\n' "$HOME/.claude" > "$saved"
  CLAUDE_CONFIG_DIR="$HOME/.claude-x" run
  used "$HOME/.claude-x" && mentions "Perfil: $HOME/.claude-x (variable" &&
    [ "$(cat "$saved")" = "$HOME/.claude" ]
}

detection() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  mkdir "$HOME/.claude-mem" "$HOME/.claude-partial"
  printf '@AI-NATIVE-SDLC.md\n' > "$HOME/.claude-partial/CLAUDE.md"
  run
  stopped && mentions "$HOME/.claude-x" && mentions "$HOME/.claude " &&
    ! mentions "$HOME/.claude-mem" && ! mentions "$HOME/.claude-partial"
}

saved_profile() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  printf '%s\n' "$HOME/.claude-x" > "$saved"
  # The copied runner may already differ from the clone's committed version.
  before=$(git -C "$tmp/clone" status --short --untracked-files=all) || return 1
  run
  used "$HOME/.claude-x" && mentions "Perfil: $HOME/.claude-x (elección guardada" &&
    mentions "$saved" && mentions CLAUDE_CONFIG_DIR &&
    after=$(git -C "$tmp/clone" status --short --untracked-files=all) &&
    [ "$before" = "$after" ]
}

stale() {
  profile "$HOME/.claude"
  printf '%s\n' "$HOME/.claude-x" > "$saved"
  run
  used "$HOME/.claude" && mentions 'ya no es candidata' && mentions "$HOME/.claude-x"
}

single() {
  profile "$HOME/.claude-x"
  run
  used "$HOME/.claude-x" && mentions "Perfil: $HOME/.claude-x (único candidato" && [ ! -e "$saved" ]
}

interactive() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  status=0
  printf '2\n' | script -qec 'sh "$runner" > "$HOME/out" 2> "$HOME/err"' /dev/null > "$HOME/tty" ||
    status=$?
  cp "$HOME/out" "$tmp/out"
  cp "$HOME/err" "$tmp/err"
  used "$HOME/.claude-x" && mentions "2) $HOME/.claude-x" &&
    mentions "Perfil: $HOME/.claude-x (elegido ahora" &&
    [ "$(cat "$saved")" = "$HOME/.claude-x" ] || return 1
  : > "$calls"
  run
  used "$HOME/.claude-x" && mentions 'elección guardada' && ! mentions "2) $HOME/.claude-x"
}

noninteractive() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  run
  stopped && mentions "$HOME/.claude " && mentions "$HOME/.claude-x" &&
    mentions 'CLAUDE_CONFIG_DIR=<perfil> evals/run.sh' && mentions 'memoria'
}

missing() {
  run
  stopped && mentions install.sh
}

outside_clone() {
  profile "$HOME/.claude-x"
  mkdir "$tmp/standalone"
  cp "$runner" "$tmp/standalone/run.sh"
  original_runner=$runner
  runner="$tmp/standalone/run.sh"
  run
  runner=$original_runner
  used "$HOME/.claude-x" && mentions 'fuera de un clon de git' && [ ! -e "$saved" ]
}

check explicit explicit
check detection detection
check saved saved_profile
check stale stale
check single single
if command -v script >/dev/null 2>&1; then
  check interactive interactive
else
  skipped=$((skipped + 1))
  printf 'SKIP interactive (falta script de util-linux)\n'
fi
check noninteractive noninteractive
check missing missing
check outside-clone outside_clone

printf '%s passed, %s failed, %s skipped\n' "$passed" "$failed" "$skipped"
[ "$failed" -eq 0 ]
