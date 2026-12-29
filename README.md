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

## Files

| File | Role |
| --- | --- |
| `index.html` | UI |
| `protocols.json` | Exercises by category, with how-to and source links |
| `server.py` | Local server: frees the port, serves the page, saves `logs.json` |
