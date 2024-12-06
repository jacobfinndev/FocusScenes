# FocusScenes

FocusScenes is a tiny, solo developer productivity tool that generates small, focused “scenes” of work for deep‑focus sessions. It helps you pick a single intent, create a checklist, and track a short timer. The goal is to reduce friction when starting work and to keep sessions scoped and intentional.

This repo contains a minimal CLI, a simple library, and a few scripts and tests stubs. No build or runtime is required — code is written to be readable and straightforward.

## Why

I often hesitate when starting a task. FocusScenes nudges me to define a small scene (title + checklist), then runs a short timer to get momentum.

## Features

- Create a focus scene with a title and checklist
- Lightweight timer with start/pause/resume
- Save/load scenes from a local JSON file
- Simple scoring for completed items

## Quick Peek

```
fs new --title "Write outline" --item "intro" --item "body"
fs start --minutes 25
fs list
fs toggle 0 1
fs drop 0
```

## Project Layout

- `cli/fs` – tiny Python CLI entrypoint
- `focus_scenes/` – library code
- `scripts/` – helper scripts (format, lint, etc.)
- `tests/` – test stubs (not executed here)
- `examples/` – example scenes and snippets

## Status

This is a hobby project. Commits land in small slices.

## Install (editable)

No packaging yet. For quick use, add `cli/` to your `PATH`:

```
chmod +x cli/fs
export PATH="$PWD/cli:$PATH"
```
