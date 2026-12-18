# MVP — install in Claude Desktop (DXT)

How YOU get MVP in Claude Desktop:

## Build and install
Zip this folder's contents → rename to `mvp.dxt`:
- manifest.json
- SKILL.md and `references/` (the protocol, from `skills/mvp/`)

Double-click `mvp.dxt` or drag it into Claude Desktop, then trigger with `mvp this: [your idea]`.

The manifest:
{
  "dxt_version": "0.1.0",
  "name": "mvp",
  "display_name": "MVP — From Chat to Product",
  "version": "0.1.0",
  "description": "Analyze -> premortem -> regression -> act. Self-evolving MVP methodology.",
  "author": { "name": "theslayerrway", "url": "https://github.com/theslayerrway/MVP" },
  "license": "MIT",
  "tools": [],
  "prompts": [
    { "name": "mvp", "description": "Run the MVP protocol on a project",
      "arguments": [{ "name": "input", "description": "project path or idea", "required": true }] }
  ]
}

Repo: https://github.com/theslayerrway/MVP
