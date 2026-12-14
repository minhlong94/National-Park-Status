#!/usr/bin/env python3
"""Build data/road-conditions.js: the road condition tables that parks post on their conditions page (R51).

Some parks (for example Capitol Reef) keep a table "Road Name | Condition | Updated on" on
https://www.nps.gov/<code>/planyourvisit/conditions.htm, one table for each district. The NPS API does not have
this data, and a browser cannot read nps.gov pages, so this script reads the tables for all parks.

A table is used when its first row has a "Road" column and a "Condition" (or "Status") column.
The heading above the table (for example "Fruita Historic District") is the district name.

The workflow .github/workflows/update-conditions.yml runs this script every 6 hours.

The nps.gov pages are sometimes very slow (minutes for one page). Thus the script reads 4 parks at the same time,
and it stops at DEADLINE (R77). A park that it could not read keeps its data from the last run.
"""
import datetime as dt
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_history as fh  # noqa: E402  (load_parks)

OUT = fh.ROOT / "data" / "road-conditions.js"
PAGES = ["planyourvisit/conditions.htm", "planyourvisit/road-conditions.htm", "planyourvisit/roads.htm"]
WORKERS = 4                 # parks read at the same time
TIMEOUT = 25                # seconds for one network step of a request
DEADLINE = 7 * 60           # seconds: after this, no new requests (the workflow step stops at 12 minutes)
START = time.monotonic()


def left():
    return DEADLINE - (time.monotonic() - START)


def get(url):
    """The page text; "" if the page does not exist; None if the request failed or there is no time left."""
    if left() <= 0:
        return None
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=max(5, min(TIMEOUT, left()))) as r:
            if r.geturl().rstrip("/").endswith("/index.htm"):
                return ""  # NPS sends a missing page to the park home page
            return r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return "" if e.code == 404 else None
    except Exception:  # noqa: BLE001
        return None


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def tables(page):
    """[(heading, [[cell, ...], ...]), ...] for each table, with the last heading before it."""
    out = []
    for m in re.finditer(r"<table.*?</table>", page, flags=re.S | re.I):
        heads = re.findall(r"<h[2-5][^>]*>(.*?)</h[2-5]>", page[:m.start()], flags=re.S | re.I)
        rows = [re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, flags=re.S | re.I)
                for tr in re.findall(r"<tr.*?</tr>", m.group(0), flags=re.S | re.I)]
        out.append((clean(heads[-1]) if heads else "", [r for r in rows if any(clean(c) for c in r)]))
    return out


def lead(cell):
    """The main part of a cell: its first bold text, or its first line. Some parks add a long description after it."""
    b = re.search(r"<(strong|b)\b[^>]*>(.*?)</\1>", cell, flags=re.S | re.I)
    if b and clean(b.group(2)):
        return clean(b.group(2)).rstrip(":")
    first = re.split(r"<br\s*/?>|</p>|</div>|\n", cell.strip(), maxsplit=1)[0]
    return clean(first) or clean(cell)


def road_tables(page):
    districts = []
    for head, rows in tables(page):
        if len(rows) < 2:
            continue
        h = [clean(c).lower() for c in rows[0]]
        road = next((i for i, c in enumerate(h) if "road" in c), None)
        cond = next((i for i, c in enumerate(h) if "condition" in c or "status" in c), None)
        if road is None or cond is None or road == cond:
            continue
        date = next((i for i, c in enumerate(h) if "updated" in c or "date" in c), None)
        roads = []
        for r in rows[1:]:
            if len(r) <= max(road, cond) or not clean(r[road]) or not clean(r[cond]):
                continue
            n, c = lead(r[road]), lead(r[cond])
            if re.match(r"(?i)see (the )?", c):
                continue  # a pointer to another table, not a condition
            note = clean(r[cond])[len(c):].strip(" .—-:") if clean(r[cond]).startswith(c) else ""
            roads.append({"n": n[:90], "c": c[:90], "x": note[:240], "d": clean(r[date]) if date is not None and date < len(r) else ""})
        if roads:
            districts.append({"name": head, "roads": roads})
    return districts


def read_park(code):
    """(code, data or None, True if all pages were read). A park without a table and with a failed page is not complete."""
    complete = True
    for pg in PAGES:
        url = f"https://www.nps.gov/{code}/planyourvisit/{pg.split('/')[-1]}"
        page = get(url)
        if page is None:
            complete = False
            continue
        d = road_tables(page) if page else []
        if d:
            m = re.search(r"(?i)road conditions? update[sd]? as of\s*([0-9/]+)", clean(page))
            print(f"  {code}: {sum(len(x['roads']) for x in d)} roads in {len(d)} tables from {pg}", flush=True)
            return code, {"src": url, "asOf": m.group(1) if m else "", "districts": d}, True
    return code, None, complete


def load_old():
    if not OUT.exists():
        return {}
    m = re.search(r"window\.PARK_ROADCOND = (\{.*\});", OUT.read_text(encoding="utf-8"), re.S)
    return json.loads(m.group(1)).get("parks", {}) if m else {}


def main():
    parks = fh.load_parks()
    old = load_old()
    out = {"built": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "parks": {}}
    codes = sorted({p["code"] for p in parks})
    with ThreadPoolExecutor(WORKERS) as ex:
        results = list(ex.map(read_park, codes))
    kept = []
    for code, data, complete in results:
        if data:
            out["parks"][code] = data
        elif not complete and code in old:
            out["parks"][code] = old[code]  # the page did not load: keep the data of the last run
            kept.append(code)
    out["parks"] = dict(sorted(out["parks"].items()))
    failed = [c for c, d, ok in results if not d and not ok]
    print(f"{len(codes)} parks in {time.monotonic() - START:.0f} s. Not read (slow or failed): {len(failed)}"
          + (f". Kept the last data for: {kept}" if kept else ""), flush=True)
    print("parks with road condition tables:", sorted(out["parks"]), flush=True)
    OUT.write_text("// Generated by scripts/fetch_conditions.py. Do not edit by hand.\n"
                   "// n = road, c = condition, x = more text about the condition, d = date of the condition (as the park writes it).\n"
                   "window.PARK_ROADCOND = " + json.dumps(out, separators=(",", ":"), ensure_ascii=False) + ";\n", encoding="utf-8")
    print("wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
