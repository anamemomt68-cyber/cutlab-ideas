# cutlab-ideas

The idea bank for the **CUTLAB** Android app. When you tap refresh, the app downloads `ideas.json` from:

```
https://raw.githubusercontent.com/anamemomt68-cyber/cutlab-ideas/main/ideas.json
```

New ideas are added every week. The app shows the ones it has not seen before as «جديد ✨», and keeps the ones you already saved to «أفكاري».

## Format

`ideas.json` holds:

- `schema`: the format version. It is `1` now.
- `updated`: the date of the last update.
- `batch`: the name of the last batch of ideas.
- `categories`: `mystery` (غموض), `montage` (مونتاج), `animation` (أنيميشن), `ai`, and `bts` (كواليس).
- `ideas`: the list of ideas. Each idea has these fields:
  - `id`: never changes and is never reused, for example `mys-013`.
  - `cat`, `type`, `title`, `sub`.
  - `length`: 30, 45 or 60 seconds.
  - `hook`: what to say in the first 3 seconds.
  - `beats`: the reel broken into timed parts, each with `t`, `name` and `desc`.
  - `sources`: links that back up the facts. Every real story must have at least one.
  - `tags`, and `added`: the date the idea was added.

Before every push, run `python3 validate.py`.
