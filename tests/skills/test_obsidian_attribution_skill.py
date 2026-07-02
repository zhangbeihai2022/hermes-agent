"""Consistency tests for the obsidian skill's AI-attribution kit.

The kit spans SKILL.md rules, a CSS snippet, note templates, and a universal
prompt reference. These tests keep the callout vocabulary and frontmatter
contract in sync across all of them.
"""

import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
SKILL_DIR = REPO / "skills" / "note-taking" / "obsidian"
TEMPLATES = SKILL_DIR / "templates"
REFERENCES = SKILL_DIR / "references"

CALLOUTS = ["ai", "ai-work", "ai-edited"]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_kit_files_exist():
    for path in [
        SKILL_DIR / "SKILL.md",
        TEMPLATES / "ai-attribution.css",
        TEMPLATES / "ai-note.md",
        TEMPLATES / "ai-attribution-demo.md",
        TEMPLATES / "ai-attribution-self-check.md",
        REFERENCES / "ai-attribution-prompt.md",
    ]:
        assert path.is_file(), f"missing {path}"


def test_skill_description_length():
    text = read(SKILL_DIR / "SKILL.md")
    match = re.search(r"^description: (.*)$", text, re.MULTILINE)
    assert match, "SKILL.md frontmatter must have a description"
    assert len(match.group(1)) <= 60, len(match.group(1))


def test_css_defines_all_callouts():
    css = read(TEMPLATES / "ai-attribution.css")
    for name in CALLOUTS:
        assert f'.callout[data-callout="{name}"]' in css, name
    # ai-note page banner for source: ai notes
    assert ".ai-note" in css
    assert css.count("{") == css.count("}"), "unbalanced braces in CSS"


def test_skill_md_states_attribution_contract():
    text = read(SKILL_DIR / "SKILL.md")
    assert "source: ai" in text
    assert "source: mixed" in text
    # AI must never claim human authorship
    assert "Never write `source: human`" in text
    assert "[!ai]" in text and "[!ai-work]" in text and "[!ai-edited]" in text
    # ai-edited is reserved for the human
    assert "Never write `[!ai-edited]` yourself" in text
    # install procedure targets the snippets directory
    assert ".obsidian/snippets/ai-attribution.css" in text


def test_templates_use_consistent_markers():
    demo = read(TEMPLATES / "ai-attribution-demo.md")
    for name in CALLOUTS:
        assert f"[!{name}]" in demo, f"demo note must show [!{name}]"
    assert re.search(r"^source: mixed$", demo, re.MULTILINE)

    note = read(TEMPLATES / "ai-note.md")
    assert re.search(r"^source: ai$", note, re.MULTILINE)
    assert re.search(r"^cssclasses: ai-note$", note, re.MULTILINE)
    assert "[!ai]" in note

    check = read(TEMPLATES / "ai-attribution-self-check.md")
    for name in CALLOUTS:
        assert f"[!{name}]" in check


def test_universal_prompt_covers_core_rules():
    text = read(REFERENCES / "ai-attribution-prompt.md")
    # both language variants present
    assert "```text" in text
    # rule 1: self-marking callouts
    for name in ["[!ai]", "[!ai-work]", "[!ai-edited]"]:
        assert name in text, name
    # rule 2: no first-person masquerade
    assert "第一人称" in text and "first-person" in text
    # rule 3: analysis vs labor distinction
    assert "AI 整理" in text and "your labor" in text
    # rule 4: frontmatter contract, human-only downgrade
    assert "source: ai" in text and "source: mixed" in text
    assert "source: human" in text
