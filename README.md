# sagent-tasks

A small Flask API (users, password reset, sessions, uploads, validators) used
to demonstrate **Sagent**, a VS Code extension that shows who wrote each line,
flags risky code an AI assistant wrote, and keeps a private record of how you
judge that code.

The code is ordinary. What makes it a demo is `.sagent/demo.json`: a static
dataset Sagent reads in place of the live sources a real deployment would
need.

## Use it

1. Install Sagent (`sagent-0.1.0.vsix` in the extension folder).
2. Open this folder in VS Code. Sagent asks whether to load the showcase.
3. Or use the Command Palette:
   - **Sagent: Demo: load a scene**: Showcase, or Task 1 to 4 of the
     cognitive walkthrough. Loading a scene resets the demo files.
   - **Sagent: Demo: play an agent edit**: replays a Copilot agent edit
     (streamed into the file, then Keep or Undo).
   - **Sagent: Demo: open the demo data file** and **remove demo data**.

## What is live and what is demo data

| Sagent feature | In this demo |
|---|---|
| Risk flags, hover cards, examples | Live: Sagent's rules run on the code |
| Who wrote which lines | Demo data (`blocks`), plus live tracking of every edit you make |
| Replayed agent edits | Demo data (`agentEdits`); look time is measured live |
| Weekly note, My record, assistant comparison | Demo data (`history`) plus what you do during the demo |
| Confidence checks | Recorded results (`confidence`); other code goes to a local model if one is running |

Times in the dataset are relative ("tue 16:12", "yesterday 23:04", "now-2m"),
so the demo week is always the current one. See `.sagent/README.md` to change
the data.

## Run the app (optional)

```
pip install -r requirements.txt
python init_db.py
flask --app users run
```
