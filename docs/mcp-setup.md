# AInotate MCP server: install and client setup

How to run `ainotate mcp` in Claude Desktop and other MCP clients. The agent skill and the
Claude plugin link here; the plugin itself starts the server without any of this.

## Install

```bash
brew install dontpayfull/tap/ainotate   # or: pipx install "ainotate[all]" / uv tool install "ainotate[all]"
ainotate doctor                         # prints the Chromium download command
```

No install at all: the Claude plugin (`/plugin marketplace add dontpayfull/AInotate` in Claude
Code; Customize > Plugins > Add marketplace in Cowork) and the Desktop extension
(`ainotate-<version>.mcpb` from the GitHub releases) fetch AInotate themselves.

## Claude Desktop

Edit `claude_desktop_config.json` (Claude menu > Settings > Developer > Edit Config), then quit
and reopen Claude.

- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json` (Windows support is experimental:
  implemented and unit-tested with mocks, not yet verified on real machines)

Installed with Homebrew, pipx or uv tool:
```json
{"mcpServers": {"ainotate": {"command": "ainotate", "args": ["mcp"]}}}
```

Without installing, through `uvx`:
```json
{"mcpServers": {"ainotate": {"command": "uvx",
  "args": ["--from", "ainotate[all]", "ainotate", "mcp"]}}}
```

Claude Desktop does not read your shell profile, so `ainotate` or `uvx` may not be on its PATH.
Use the full path from `which ainotate` (macOS) or `where ainotate` (Windows):
```json
{"mcpServers": {"ainotate": {
  "command": "/Users/you/.local/bin/ainotate", "args": ["mcp"]}}}
```
```json
{"mcpServers": {"ainotate": {
  "command": "C:\\Users\\you\\.local\\bin\\ainotate.exe", "args": ["mcp"]}}}
```

Optional environment (inside the server entry): `"env": {"AINOTATE_OUTPUT_DIR": "...",
"AINOTATE_CDP": "http://127.0.0.1:9222"}`.

## Other clients

Any MCP client that starts stdio servers works with the same command and args: Claude Code
(`claude mcp add ainotate -- ainotate mcp`), Cursor, Windsurf, Zed and others, each in its own
config file.
