#!/usr/bin/env bash
# Install Enxa only: no Codex launch, config.toml changes, or terminal JSON import.
set -euo pipefail

usage() {
  cat <<'HELP'
Usage: bash scripts/install.sh [--dry-run]
  Copy this repo's enxa.tmTheme to CODEX_HOME/themes (overwrites enxa only).
  --dry-run   Print the plan without writing files.
  --help      Show this help.
Environment: CODEX_HOME selects the Codex user directory (default: HOME/.codex).
Run in Git Bash, or in WSL/Linux for that environment's Codex user directory.
Installation does not select the theme; use /theme or tui.theme="enxa" in Codex.
HELP
}

dry_run=false
while (($#)); do
  case "$1" in
    --dry-run) dry_run=true ;;
    --help|-h) usage; exit 0 ;;
    *) printf 'Unknown option: %s\n' "$1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
project_root="$(cd -- "$script_dir/.." && pwd -P)"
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

codex_home="$(to_shell_path "${CODEX_HOME:-${HOME:?HOME must be set}/.codex}")"
case "$codex_home" in /*) ;; *) codex_home="$PWD/$codex_home" ;; esac
theme_dir="$codex_home/themes"
installed_theme="$theme_dir/enxa.tmTheme"

[[ -f "$source_theme" ]] || { printf 'Missing source theme: %s\n' "$source_theme" >&2; exit 2; }

if $dry_run; then
  printf 'Mode: dry-run (no file writes)\n'
  printf 'Theme source: %s\nTheme destination: %s\n' "$source_theme" "$installed_theme"
  printf 'Plan: copy source theme, overwriting enxa.tmTheme only.\n'
  exit 0
fi

mkdir -p -- "$theme_dir"
if [[ -f "$installed_theme" ]] && cmp -s -- "$source_theme" "$installed_theme"; then
  printf 'Already up to date: %s\n' "$installed_theme"
else
  cp -- "$source_theme" "$installed_theme"
  printf 'Installed: %s\n' "$installed_theme"
fi
printf 'Theme files are ready. Select enxa in Codex; config.toml was not changed.\n'
