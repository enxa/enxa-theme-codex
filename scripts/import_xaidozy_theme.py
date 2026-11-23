"""Import xaidozy's code-only TextMate rules; preserve Enxa's other colors.

This converts tokenColors, not VS Code UI colors or language-server semantics.
No dependencies beyond Python's standard library are required.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

CODE_MARKER = "    <!-- Code highlighting"
MARKDOWN_MARKER = "    <!-- AI reply Markdown:"
EXCLUDED_NAMES = {"Inserted", "Deleted", "Changed"}


def parse_jsonc(text: str) -> dict:
    """Remove comments and trailing commas without changing string contents."""
    output = []
    i = 0
    in_string = False
    escaped = False
    while i < len(text):
        char = text[i]
        if in_string:
            output.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
            output.append(char)
        elif text.startswith("//", i):
            end = text.find("\n", i + 2)
            i = len(text) if end < 0 else end
            output.append("\n")
            continue
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            if end < 0:
                raise ValueError("Unterminated JSONC block comment")
            output.append(" " + "\n" * text[i:end + 2].count("\n"))
            i = end + 2
            continue
        else:
            output.append(char)
        i += 1

    text = "".join(output)
    output = []
    in_string = escaped = False
    for i, char in enumerate(text):
        if in_string:
            output.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
            output.append(char)
        elif char == ",":
            remaining = text[i + 1:].lstrip()
            if not remaining.startswith(("}", "]")):
                output.append(char)
        else:
            output.append(char)
    return json.loads("".join(output))


def normalize_color(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", value):
        raise ValueError(f"Expected an opaque RGB color, got {value!r}")
    if len(value) == 4:
        value = "#" + "".join(char * 2 for char in value[1:])
    return value.upper()


def collect_code_rules(source: dict) -> tuple[list[dict], list[dict]]:
    rules = []
    omitted = []
    for original in source["tokenColors"]:
        name = original.get("name", "Unnamed")
        if name.startswith(("Markdown -", "Markup -")) or name in EXCLUDED_NAMES:
            omitted.append({"name": name, "reason": "Markdown or Diff is preserved from Enxa"})
            continue
        scopes = original.get("scope", [])
        if isinstance(scopes, str):
            scopes = scopes.split(",")
        kept = []
        for scope in scopes:
            scope = scope.strip()
            if "*" in scope:
                omitted.append({"name": name, "scope": scope, "reason": "Wildcard scope is not ported"})
            elif "markup." in scope or "markdown" in scope:
                omitted.append({"name": name, "scope": scope, "reason": "Markdown or gutter scope is not ported"})
            elif scope:
                kept.append(scope)
        if not kept:
            continue
        settings = original.get("settings", {})
        converted = {}
        if "foreground" in settings:
            converted["foreground"] = normalize_color(settings["foreground"])
        # Codex 0.171.0 code rendering retains bold but drops italic/underline.
        # Syntect does not provide VS Code's strikethrough modifier here.
        style_words = set(settings.get("fontStyle", "").split())
        converted["fontStyle"] = "bold" if "bold" in style_words else ""
        dropped_styles = sorted(style_words - {"bold"})
        if dropped_styles:
            omitted.append({"name": name, "styles": dropped_styles, "reason": "Not rendered by Codex 0.171.0 code highlighting"})
        # Keep original rule order, duplicates, and compound scope ancestry.
        rules.append({"name": "Xaidozy: " + name, "scope": kept, "settings": converted})
    return rules, omitted


def render_code_rules(rules: list[dict]) -> str:
    lines = [
        "    <!-- Code highlighting imported from installed xaidozy theme tokenColors. -->",
        "    <!-- Compound selectors retain ancestry; actual matches depend on Codex grammars. -->",
    ]
    for rule in rules:
        lines.extend([
            "    <dict>",
            f"      <key>name</key><string>{escape(rule['name'])}</string>",
            f"      <key>scope</key><string>{escape(', '.join(rule['scope']))}</string>",
            "      <key>settings</key><dict>",
        ])
        for key, value in rule["settings"].items():
            lines.append(f"        <key>{key}</key><string>{escape(value)}</string>")
        lines.extend(["      </dict>", "    </dict>"])
    return "\n".join(lines) + "\n\n"


def rewrite_theme(existing: str, rules: list[dict], default_foreground: str) -> str:
    start = existing.index(CODE_MARKER)
    end = existing.index(MARKDOWN_MARKER, start)
    prefix = existing[:start]
    prefix, replacements = re.subn(
        r"(<key>foreground</key><string>)#[0-9a-fA-F]+(</string>)",
        lambda match: match[1] + normalize_color(default_foreground) + match[2],
        prefix, count=1,
    )
    if replacements != 1:
        raise ValueError("Could not locate Enxa's default code foreground")
    result = prefix + render_code_rules(rules) + existing[end:]
    ET.fromstring(result)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="Installed xaidozy VS Code theme JSONC")
    parser.add_argument("--theme", type=Path, default=Path(__file__).resolve().parents[1] / "themes" / "enxa.tmTheme")
    args = parser.parse_args()
    source = parse_jsonc(args.source.read_text(encoding="utf-8-sig"))
    rules, omitted = collect_code_rules(source)
    result = rewrite_theme(args.theme.read_text(encoding="utf-8-sig"), rules, source["colors"]["editor.foreground"])
    args.theme.write_text(result, encoding="utf-8", newline="\n")
    print(json.dumps({
        "source_name": source.get("name"),
        "source_file": str(args.source),
        "theme_file": str(args.theme),
        "source_rules": len(source["tokenColors"]),
        "imported_code_rules": len(rules),
        "imported_code_selectors": sum(len(rule["scope"]) for rule in rules),
        "default_code_foreground": normalize_color(source["colors"]["editor.foreground"]),
        "omitted": omitted,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
