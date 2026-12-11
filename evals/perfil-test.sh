#!/bin/sh
set -eu

repo=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0
trap 'exit 1' HUP INT TERM

git_root=$(git -C "$repo" rev-parse --show-toplevel)
prefix=$(git -C "$repo" rev-parse --show-prefix)
git clone -q --no-hardlinks "$git_root" "$tmp/clone"
runner="$tmp/clone/${prefix}evals/run.sh"
cp "$repo/evals/run.sh" "$runner"
saved="$tmp/clone/.git/ai-native-sdlc/perfil-evals"
git clone -q --no-hardlinks "$git_root" "$tmp/other"
other_saved="$tmp/other/.git/ai-native-sdlc/perfil-evals"
git -C "$tmp/clone" worktree add -q --detach "$tmp/linked-worktree"
cp "$runner" "$tmp/linked-worktree/${prefix}evals/run.sh"
mkdir "$tmp/standalone"
cp "$runner" "$tmp/standalone/run.sh"
mkdir -p "$tmp/bin" "${saved%/*}" "${other_saved%/*}"
cat > "$tmp/bin/claude" <<'FAKE'
#!/bin/sh
if [ -d "${CLAUDE_CONFIG_DIR-}" ]; then
  printf '%s\n' "$CLAUDE_CONFIG_DIR" >> "$calls"
else
  printf 'perfil inexistente: %s\n' "${CLAUDE_CONFIG_DIR-}" >> "$calls"
fi
FAKE
chmod +x "$tmp/bin/claude"
PATH="$tmp/bin:$PATH"
export PATH runner calls HOME
unset CLAUDE_CONFIG_DIR

profile() {
  plugin="$1/plugins/cache/project-supervisor/project-supervisor/test version"
  hook="$plugin/ai-native-sdlc/skills/ai-native-sdlc/scripts/load-intent.sh"
  mkdir -p "${hook%/*}"
  printf '@AI-NATIVE-SDLC.md\n' > "$1/CLAUDE.md"
  printf '{"enabledPlugins":{"project-supervisor@project-supervisor":true}}\n' > "$1/settings.json"
  jq -n --arg path "$plugin" '
    {version: 2, plugins: {"project-supervisor@project-supervisor": [{scope: "user", installPath: $path}]}}
  ' > "$1/plugins/installed_plugins.json"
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

relative() {
  profile "$HOME/.claude-x"
  (cd "$HOME" && CLAUDE_CONFIG_DIR=.claude-x run && used "$HOME/.claude-x")
}

empty() {
  profile "$HOME/.claude"
  CLAUDE_CONFIG_DIR='' run
  stopped && mentions 'CLAUDE_CONFIG_DIR está vacío'
}

detection() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  mkdir "$HOME/.claude-mem" "$HOME/.claude-partial"
  printf '@AI-NATIVE-SDLC.md\n' > "$HOME/.claude-partial/CLAUDE.md"
  profile "$HOME/.claude-disabled"
  printf '{"enabledPlugins":{"project-supervisor@project-supervisor":false}}\n' > "$HOME/.claude-disabled/settings.json"
  run
  stopped && ! mentions "$HOME/.claude-disabled" && mentions "$HOME/.claude-x" && mentions "$HOME/.claude " &&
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

foreign_git() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  printf '%s\n' "$HOME/.claude" > "$saved"
  printf '%s\n' "$HOME/.claude-x" > "$other_saved"
  export "$1=$tmp/other/.git"
  run
  unset "$1"
  used "$HOME/.claude" && mentions "$saved"
}

linked() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  printf '%s\n' "$HOME/.claude-x" > "$saved"
  (runner="$tmp/linked-worktree/${prefix}evals/run.sh"; run; used "$HOME/.claude-x" && mentions "$saved")
}

nested() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x/sub"
  printf '%s\n' "$HOME/.claude-x/sub" > "$saved"
  run
  used "$HOME/.claude" && mentions 'ya no es candidata' && mentions "$HOME/.claude-x/sub"
}

plugin_only() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  rm "$HOME/.claude-x/CLAUDE.md"
  run
  used "$HOME/.claude" && mentions 'único candidato'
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

pty_run() {
  status=0
  printf '%s\n' "$1" | script -qec 'sh "$runner" > "$HOME/out"' /dev/null > "$tmp/err" ||
    status=$?
  cp "$HOME/out" "$tmp/out" || return 1
}

interactive() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  pty_run 2 || return 1
  used "$HOME/.claude-x" && mentions "2) $HOME/.claude-x" &&
    mentions "Perfil: $HOME/.claude-x (elegido ahora" &&
    [ "$(cat "$saved")" = "$HOME/.claude-x" ] || return 1
  : > "$calls"
  run
  used "$HOME/.claude-x" && mentions 'elección guardada' && ! mentions "2) $HOME/.claude-x"
}

captured_stderr() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  status=0
  printf '2\n' |
    script -qec 'test -t 0 && sh "$runner" > "$HOME/out" 2> "$HOME/err"' /dev/null > "$HOME/tty" ||
    status=$?
  cp "$HOME/out" "$tmp/out" && cp "$HOME/err" "$tmp/err" || return 1
  stopped && mentions 'hay varios perfiles candidatos' && ! mentions 'Número de perfil' &&
    [ ! -e "$saved" ]
}

invalid_choice() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  pty_run 3 || return 1
  stopped && mentions 'el número de perfil no es válido' && [ ! -e "$saved" ]
}

interactive_outside_clone() {
  profile "$HOME/.claude"
  profile "$HOME/.claude-x"
  (runner="$tmp/standalone/run.sh"
   pty_run 2 && used "$HOME/.claude-x" &&
     mentions 'fuera de un clon de git' && mentions 'elegido ahora' &&
     [ ! -e "$saved" ] && [ "$(ls -A "$tmp/standalone")" = run.sh ])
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
  stopped && mentions "Instalá el plugin project-supervisor"
}

missing_hook() {
  profile "$HOME/.claude-x"
  rm "$HOME/.claude-x/plugins/installed_plugins.json"
  run
  stopped && mentions 'No se pudo ubicar el hook' && mentions 'project-supervisor'
}

outside_clone() {
  profile "$HOME/.claude-x"
  (runner="$tmp/standalone/run.sh"
   run
   used "$HOME/.claude-x" && mentions 'fuera de un clon de git' && [ ! -e "$saved" ])
}

check explicit explicit
check relative relative
check empty empty
check detection detection
check saved saved_profile
check foreign-git-dir foreign_git GIT_DIR
check foreign-git-common-dir foreign_git GIT_COMMON_DIR
check linked linked
check nested nested
check plugin-only plugin_only
check stale stale
check single single
if command -v script >/dev/null 2>&1; then
  check interactive interactive
  check captured-stderr captured_stderr
  check invalid-choice invalid_choice
  check interactive-outside-clone interactive_outside_clone
else
  for name in interactive captured-stderr invalid-choice interactive-outside-clone; do
    skipped=$((skipped + 1))
    printf 'SKIP %s (falta script de util-linux)\n' "$name"
  done
fi
check noninteractive noninteractive
check missing missing
check missing-hook missing_hook
check outside-clone outside_clone

printf '%s passed, %s failed, %s skipped\n' "$passed" "$failed" "$skipped"
[ "$failed" -eq 0 ]
