---
title: "Obsidian — Read, search, create, and edit notes in the Obsidian vault"
sidebar_label: "Obsidian"
description: "Read, search, create, and edit notes in the Obsidian vault"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Obsidian

Read, search, create, and edit notes in the Obsidian vault.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/note-taking/obsidian` |
| Platforms | linux, macos, windows |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Hermes loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# Obsidian Vault

Use this skill for filesystem-first Obsidian vault work: reading notes, listing notes, searching note files, creating notes, appending content, and adding wikilinks.

## Vault path

Use a known or resolved vault path before calling file tools.

The documented vault-path convention is the `OBSIDIAN_VAULT_PATH` environment variable, for example from `~/.hermes/.env`. If it is unset, use `~/Documents/Obsidian Vault`.

File tools do not expand shell variables. Do not pass paths containing `$OBSIDIAN_VAULT_PATH` to `read_file`, `write_file`, `patch`, or `search_files`; resolve the vault path first and pass a concrete absolute path. Vault paths may contain spaces, which is another reason to prefer file tools over shell commands.

If the vault path is unknown, `terminal` is acceptable for resolving `OBSIDIAN_VAULT_PATH` or checking whether the fallback path exists. Once the path is known, switch back to file tools.

## Read a note

Use `read_file` with the resolved absolute path to the note. Prefer this over `cat` because it provides line numbers and pagination.

## List notes

Use `search_files` with `target: "files"` and the resolved vault path. Prefer this over `find` or `ls`.

- To list all markdown notes, use `pattern: "*.md"` under the vault path.
- To list a subfolder, search under that subfolder's absolute path.

## Search

Use `search_files` for both filename and content searches. Prefer this over `grep`, `find`, or `ls`.

- For filenames, use `search_files` with `target: "files"` and a filename `pattern`.
- For note contents, use `search_files` with `target: "content"`, the content regex as `pattern`, and `file_glob: "*.md"` when you want to restrict matches to markdown notes.

## Create a note

Use `write_file` with the resolved absolute path and the full markdown content. Prefer this over shell heredocs or `echo` because it avoids shell quoting issues and returns structured results.

## Append to a note

Prefer a native file-tool workflow when it is not awkward:

- Read the target note with `read_file`.
- Use `patch` for an anchored append when there is stable context, such as adding a section after an existing heading or appending before a known trailing block.
- Use `write_file` when rewriting the whole note is clearer than constructing a fragile patch.

For an anchored append with `patch`, replace the anchor with the anchor plus the new content.

For a simple append with no stable context, `terminal` is acceptable if it is the clearest safe option.

## Targeted edits

Use `patch` for focused note changes when the current content gives you stable context. Prefer this over shell text rewriting.

## Wikilinks

Obsidian links notes with `[[Note Name]]` syntax. When creating notes, use these to link related content.

## AI attribution (mandatory for every vault write)

The vault follows a strict provenance convention: bare text belongs to the human; everything an AI writes must carry its own visible marker. Apply these rules to all content you create or append — never produce unmarked prose in a note.

Frontmatter rules:

- Creating a new note → include `source: ai`, `ai_tool: hermes`, and `cssclasses: ai-note` in the frontmatter.
- Appending to an existing note that has no `source` field → add `source: mixed` (do not add `cssclasses`).
- Never write `source: human`, and never remove or downgrade an existing `source` value — only the human may declare human authorship.

Body rules — wrap every block you write in one of these callouts:

- `> [!ai] AI 分析 — Hermes · YYYY-MM-DD` — your own analysis, opinions, or conclusions.
- `> [!ai-work] AI 整理 — Hermes · YYYY-MM-DD` — reorganizing or summarizing the user's own ideas (their content, your labor). When unsure which applies, use `[!ai]`.
- Never write `[!ai-edited]` yourself — that marker is reserved for the human to apply after editing an AI block.

Additional constraints:

- Always put the tool name and date in the callout title so attribution survives without CSS.
- Never write in the user's first-person voice, and never rewrite or delete the human's bare paragraphs unless explicitly asked; put additions in your own callout blocks instead.
- If the user asks you to build on an `[!ai]` block that they appear to have edited, remind them to change it to `[!ai-edited]`.

## Install the attribution kit (one-time setup)

When the user asks to set up AI attribution / provenance for their vault:

1. Resolve the vault path (see above).
2. Copy `templates/ai-attribution.css` (relative to this skill directory) to `<vault>/.obsidian/snippets/ai-attribution.css` using `read_file` + `write_file`.
3. Enable the snippet: read `<vault>/.obsidian/appearance.json` and add `"ai-attribution"` to the `enabledCssSnippets` array (create the array if missing). If the file cannot be edited safely, tell the user to enable it under Settings → Appearance → CSS snippets.
4. Copy `templates/ai-note.md` into the user's template folder — check `<vault>/.obsidian/templates.json` (`folder` key) and the Templater config `<vault>/.obsidian/plugins/templater-obsidian/data.json` (`templates_folder` key) with `read_file`; if neither exists, copy it to the vault root as `AI 笔记模板.md`.
5. Create `<vault>/AI 溯源/示例笔记.md` from `templates/ai-attribution-demo.md`, `<vault>/AI 溯源/月度自检.md` from `templates/ai-attribution-self-check.md`, and `<vault>/AI 溯源/给其他 AI 工具的指令.md` from `references/ai-attribution-prompt.md`.
6. Verify: confirm the snippet file exists, `appearance.json` lists it, and the three notes render the `[!ai]`, `[!ai-work]`, and `[!ai-edited]` callouts. Ask the user to reload Obsidian if styles do not appear.
