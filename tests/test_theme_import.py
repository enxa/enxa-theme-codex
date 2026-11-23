"""Unit tests for code-only theme import and preservation boundaries."""
import json
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from import_xaidozy_theme import collect_code_rules, normalize_color, parse_jsonc, rewrite_theme


class ThemeImportTests(unittest.TestCase):
    def test_jsonc_preserves_strings_and_accepts_comments_and_trailing_commas(self):
        source = r'''{
          // line comment
          "url": "https://example.com/a/*literal*/", /* block */
          "literal": ",}",
          "escaped": "quote: \" // string", 
          "array": ["x",],
        }'''
        actual = parse_jsonc(source)
        self.assertEqual(actual["url"], "https://example.com/a/*literal*/")
        self.assertEqual(actual["literal"], ",}")
        self.assertEqual(actual["escaped"], 'quote: " // string')
        self.assertEqual(actual["array"], ["x"])

    def test_jsonc_unterminated_block_comment_fails(self):
        with self.assertRaises(ValueError):
            parse_jsonc('{"x": 1, /*')

    def test_normalize_colors_and_reject_alpha(self):
        self.assertEqual(normalize_color("#5f5"), "#55FF55")
        self.assertEqual(normalize_color("#f07178"), "#F07178")
        for value in ("#abcd", "#00000050", "invalid", "#xyz"):
            with self.assertRaises(ValueError):
                normalize_color(value)

    def test_rule_filtering_order_and_supported_styles(self):
        source = {"tokenColors": [
            {"name": "Mixed", "scope": ["string", "markup.heading"], "settings": {"foreground": "#5ff", "fontStyle": "bold italic"}},
            {"name": "Markdown - Mixed", "scope": ["punctuation.section.class.end"], "settings": {"foreground": "#fff"}},
            {"name": "Inserted", "scope": ["markup.inserted"], "settings": {"foreground": "#fff"}},
            {"name": "URL", "scope": ["*url*", "*link*"], "settings": {"foreground": "#f5f"}},
            {"name": "Duplicate", "scope": "string", "settings": {"foreground": "#f55", "fontStyle": "strikethrough"}},
        ]}
        rules, omitted = collect_code_rules(source)
        self.assertEqual([rule["name"] for rule in rules], ["Xaidozy: Mixed", "Xaidozy: Duplicate"])
        self.assertEqual([rule["scope"] for rule in rules], [["string"], ["string"]])
        self.assertEqual(rules[0]["settings"], {"foreground": "#55FFFF", "fontStyle": "bold"})
        self.assertEqual(rules[1]["settings"]["fontStyle"], "")
        self.assertTrue(any("styles" in entry for entry in omitted))

    def test_compound_scope_ancestry_is_preserved(self):
        scope = "source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json"
        rules, _ = collect_code_rules({"tokenColors": [{"name": "JSON", "scope": [scope], "settings": {"foreground": "#fa0"}}]})
        self.assertEqual(rules[0]["scope"], [scope])

    def test_rewrite_preserves_markdown_diff_accent_and_background(self):
        original = (ROOT / "themes" / "enxa.tmTheme").read_text(encoding="utf-8")
        rules, _ = collect_code_rules({"tokenColors": [{"name": "A & B", "scope": ["string"], "settings": {"foreground": "#f55"}}]})
        result = rewrite_theme(original, rules, "#0f0")
        marker = "    <!-- AI reply Markdown:"
        self.assertEqual(result[result.index(marker):], original[original.index(marker):])
        accent = "    <!-- Shared UI accent:"
        self.assertEqual(result[result.index(accent):result.index("    <!-- Code highlighting")], original[original.index(accent):original.index("    <!-- Code highlighting")])
        parsed = ET.fromstring(result)
        self.assertIn("#12171E", result)
        self.assertIn("#00FF00", result)
        self.assertIn("A &amp; B", result)
        self.assertEqual(parsed.tag, "plist")
        self.assertEqual(rewrite_theme(result, rules, "#0f0"), result)


if __name__ == "__main__":
    unittest.main()
