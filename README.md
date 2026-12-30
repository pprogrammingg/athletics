# Protocols

Static page for browsing the exercises in `protocols.json`. No npm.

## Run

From this folder:

```bash
python3 server.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000)

It uses port 8000 by default (pass another, e.g. `python3 server.py 8080`) and first stops whatever is already listening on that port. Leave that terminal open while you use the page. Opening `index.html` as a file usually cannot load the JSON.

## Use

1. Open a **category** to see its exercises
2. Click an **exercise** for its description, stats and source links
3. Close with **×**, Esc, or a click outside the dialog
4. **Search** programs by typing the start of any word in a program's name, tag or category (`ply`, `first st`), or tap **tags** to filter. Add tags to a program in `protocols.json` with `"tags": ["speed", "soccer"]`. A step can be text or `{ "name": "X Drill", "source": "https://youtube.com/watch?v=...&t=45s" }` to give a drill its own video link.

## Files

| File | Role |
| --- | --- |
| `index.html` | UI |
| `assets/icons/` | Category icons from [Tabler Icons](https://tabler.io/icons) (MIT, see `LICENSE` there); `cleat-run.svg` is adapted from Tabler's shoe |
| `protocols.json` | Exercises by category, with how-to and source links |
| `server.py` | Local server: frees the port, serves the page, saves `logs.json` |
