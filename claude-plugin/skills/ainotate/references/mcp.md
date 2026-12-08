# AInotate as an MCP server (Claude Desktop and other MCP clients)

`ainotate mcp` runs a stdio MCP server with the same operations as the CLI. Every tool returns
one JSON status (`ok`, paths, image size, warnings, suggestions) and, when it makes an image, a
JPEG preview of at most 1024 px so the model can check the result cheaply. Full-size files stay
on disk. Failures come back as `ok: false` with the problem and a suggested fix.

## Install and client setup

Installing AInotate and adding it to Claude Desktop, Claude Code, Codex, Cursor, Gemini CLI or
another MCP client: https://www.dontpayfull.com/labs/ainotate/#install lists every install
method, and https://github.com/dontpayfull/AInotate/blob/main/docs/mcp-setup.md has the config
file paths and the PATH note for Claude Desktop. The Claude plugin starts the server by itself.

Optional environment (inside the server entry): `"env": {"AINOTATE_OUTPUT_DIR": "...",
"AINOTATE_CDP": "http://127.0.0.1:9222"}`.

### Permissions

- macOS screen and window capture need Screen Recording permission for the app that runs the
  server: **Claude** (System Settings > Privacy & Security > Screen & System Audio Recording),
  then restart Claude. The `doctor` tool checks it.
- Web capture needs a Chromium build for Playwright; the `doctor` tool says whether it is there
  and links to the install steps.

## Other clients

Any MCP client that starts stdio servers works with the same command and args: Claude Code
(`claude mcp add ainotate -- ainotate mcp`), Cursor, Windsurf, Zed and others, each in its own
config file.

## Tools

| tool | what it does |
|---|---|
| `shoot` | url (or `cdp_url` + `page_url_contains`) + marks with `target` -> annotated image (`draft: true` by default) |
| `capture_web` | screenshot + rects for named targets; returns `scale` and a spec stub |
| `annotate` | render a spec on an image (`draft: true` by default) |
| `preview` | draft with the debug overlay (cyan rects, magenta label boxes) |
| `locate` | OCR: rect of a visible text on any image; flags ambiguous matches |
| `grid`, `zoom` | locate icons and unlabeled areas at full resolution |
| `capture_screen`, `list_windows`, `capture_window`, `clipboard_image` | desktop sources; `capture_window(id, targets)` measures macOS UI elements |
| `make_guide` | Markdown / HTML / PDF guide from annotated steps (`draft: true` by default) |
| `compare` | before/after plate (`draft: true` by default) |
| `animate` | APNG or GIF from several images (`draft: true` by default) |
| `copy_to_clipboard` | put an image on the clipboard for pasting |
| `doctor` | check dependencies and permissions, with exact fixes |

Resource `ainotate://spec`: the spec reference. Prompts: `annotate-guide` (step-by-step guide),
`bug-ticket` (bug report with an annotated screenshot).

## Workflow the server expects

1. Capture (`shoot` / `capture_web` / desktop tools / the user's file).
2. Locate exact rects (targets, `locate`, or `grid` then `zoom`). Never read coordinates off a
   preview: previews are downscaled.
3. `annotate` (or `shoot`): returns a draft by default. Look at the returned preview, fix the spec.
4. Check that no email, token or customer data shows anywhere in the frame.
5. Call again with `draft: false` to save permanently and give the user the path.
