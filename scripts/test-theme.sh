#!/usr/bin/env bash
# Launch interactive Codex with the local Markdown preview as its initial prompt.
# No terminal JSON import and no permanent config.toml changes.
set -euo pipefail

usage() {
  cat <<'HELP'
Usage: bash scripts/test-theme.sh [--install] [--dry-run]
  --install   Copy this repo's enxa.tmTheme to CODEX_HOME/themes (overwrites enxa only).
  --dry-run   Print the plan and command; do not copy files or launch Codex.
  --help      Show this help.
Environment: CODEX_HOME selects the Codex user directory; CODEX_BIN selects its executable.
Run in Git Bash, or in WSL/Linux with a Codex installation for that environment.
HELP
}

install=false
dry_run=false
while (($#)); do
  case "$1" in
    --install) install=true ;;
    --dry-run) dry_run=true ;;
    --help|-h) usage; exit 0 ;;
    *) printf 'Unknown option: %s\n' "$1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
project_root="$(cd -- "$script_dir/.." && pwd -P)"
preview_file="$project_root/PREVIEW.md"
source_theme="$project_root/themes/enxa.tmTheme"

windows_shell=false
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) windows_shell=true ;; esac

to_shell_path() {
  if $windows_shell; then
    cygpath -u -- "$1"
  elif [[ "$1" =~ ^[A-Za-z]: ]]; then
    if command -v wslpath >/dev/null 2>&1; then
      wslpath -u -- "$1"
    else
      printf 'Windows path requires Git Bash or WSL: %s\n' "$1" >&2
      return 2
    fi
  else
    printf '%s\n' "$1"
  fi
}

to_cli_path() {
  if $windows_shell; then cygpath -w -- "$1"; else printf '%s\n' "$1"; fi
}

codex_home="$(to_shell_path "${CODEX_HOME:-${HOME:?HOME must be set}/.codex}")"
case "$codex_home" in /*) ;; *) codex_home="$PWD/$codex_home" ;; esac
theme_dir="$codex_home/themes"
installed_theme="$theme_dir/enxa.tmTheme"

[[ -f "$preview_file" ]] || { printf 'Missing preview: %s\n' "$preview_file" >&2; exit 2; }
[[ -f "$source_theme" ]] || { printf 'Missing source theme: %s\n' "$source_theme" >&2; exit 2; }

codex_command="${CODEX_BIN:-codex}"
if [[ "$codex_command" == */* || "$codex_command" == *\\* || "$codex_command" =~ ^[A-Za-z]: ]]; then
  codex_command="$(to_shell_path "$codex_command")"
fi
if ! command -v "$codex_command" >/dev/null 2>&1 && ! $dry_run; then
  printf 'Codex not found: %s. Install it for this shell or set CODEX_BIN.\n' "$codex_command" >&2
  exit 2
fi

project_cli="$(to_cli_path "$project_root")"
preview_cli="$(to_cli_path "$preview_file")"
export CODEX_HOME="$(to_cli_path "$codex_home")"

prompt="请读取文件 $preview_cli ，将全部内容直接作为 Markdown 回复输出。不要总结、改写或省略，不要把整篇包进外层代码块；保留所有表格（包括‘表格专项测试’）、标题、列表、引用、转义和代码块。不要执行示例代码或修改文件。"

# These are command-line overrides for this run, not writes to config.toml.
# The Bash 'exec' below replaces this process; it is NOT the 'codex exec' subcommand.
args=(--cd "$project_cli" --sandbox read-only --no-alt-screen -c 'tui.theme="enxa"' "$prompt")

if $dry_run; then
  printf 'Mode: dry-run (no file writes, no Codex request)\n'
  printf 'Theme source: %s\nTheme destination: %s\n' "$source_theme" "$installed_theme"
  if $install; then printf 'Plan: copy source theme, overwriting enxa.tmTheme only.\n'; fi
  printf 'Command: '; printf '%q ' "$codex_command" "${args[@]}"; printf '\n'
  printf 'Prompt:\n%s\n' "$prompt"
  exit 0
fi

if $install; then
  bash "$script_dir/install.sh"
elif [[ ! -f "$installed_theme" ]]; then
  printf 'Theme not installed: %s\nRun with --install to copy it explicitly.\n' "$installed_theme" >&2
  exit 2
elif ! cmp -s -- "$source_theme" "$installed_theme"; then
  printf 'Installed theme differs from this repo. Run with --install to update it before testing.\n' >&2
  exit 2
fi

exec "$codex_command" "${args[@]}"
