# Sagent demo data

`demo.json` is what Sagent reads in demo mode. `demo.schema.json` gives
autocomplete and checks when you edit it in VS Code.

| Key | What it stands in for | Notes |
|---|---|---|
| `blocks` | Copilot telling Sagent which lines it wrote | `file`, `lines` ("9-13"), `at`, `request`, `edited` (lines you changed after, broken bar), `reviewed`, `before` (earlier file in this folder, or `null` for a new file) |
| `history` | Weeks of real use | One decision per item. `block` items take file, lines and time from the block; flags default to what Sagent's rules find there, and listed flags add `opened` and `reviewed`. Standalone items need `file`, `at`, `lines`, `look` (seconds on screen) and their own `flags` |
| `confidence` | A local model re-reading code | `label` (high, mixed, low), `spots` (`line`, `text`, `explanation`). Used only while the text still matches; `contains` adds a check |
| `agentEdits` | Copilot agent mode | `changes` insert `text` after `afterLine`; `request` and `reply` show up on the cards and in the Keep/Undo note |
| `scenes` | Starting states for each task | `blocks` ("all" or names), `history` ("all", "blocks" or "none"), `open`, `weeklyNote`, `hint` |
| `reset` | A clean checkout | Files copied back from `start/` whenever a scene loads |

**Times** are relative to when a scene loads: `now`, `now-2m`, `today 09:00`,
`yesterday 23:04`, `-12d 10:00`, weekday forms like `tue 16:12` (placed in the
most recent week in which all weekday times are already past), `+4s` (after
the item it belongs to), or an ISO date.

Risk flags are never written here. If a listed flag does not match what the
rules find in the code, Sagent ignores it and says so in the "Sagent demo"
output panel.

If you change a demo file on purpose, update its copy in `start/` too.
