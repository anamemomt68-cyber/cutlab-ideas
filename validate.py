"""Check ideas.json before every push: python3 validate.py"""
import json, re, sys

d = json.load(open("ideas.json", encoding="utf-8"))
errs = []
cats = {c["id"] for c in d["categories"]}
seen_ids, seen_titles = set(), set()
if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.get("updated", "")):
    errs.append("updated must be YYYY-MM-DD")
for i in d["ideas"]:
    iid = i.get("id", "?")
    for k in ("id", "cat", "type", "title", "sub", "length", "hook", "beats", "sources", "tags", "added"):
        if k not in i:
            errs.append(f"{iid}: missing {k}")
    if iid in seen_ids: errs.append(f"{iid}: duplicate id")
    seen_ids.add(iid)
    t = i.get("title", "").strip()
    if t in seen_titles: errs.append(f"{iid}: duplicate title")
    seen_titles.add(t)
    if i.get("cat") not in cats: errs.append(f"{iid}: unknown cat")
    if i.get("length") not in (30, 45, 60): errs.append(f"{iid}: length must be 30, 45 or 60")
    ts = [int(b["t"][3:]) for b in i.get("beats", [])]
    if len(ts) < 3 or ts != sorted(ts) or ts[0] != 0 or ts[-1] >= i.get("length", 0):
        errs.append(f"{iid}: beats must start at 00:00, rise, and end before length")
    if i.get("cat") == "mystery" and not i.get("sources"):
        errs.append(f"{iid}: real stories need at least one source URL")
done = json.load(open("done.json", encoding="utf-8"))["done"]
for i in d["ideas"]:
    text = " ".join([i.get("title",""), i.get("sub",""), i.get("hook","")] + i.get("tags", [])).lower()
    for t in done:
        for kw in t.get("keywords", []):
            if kw.lower() in text:
                errs.append(f"{i.get('id')}: repeats a topic already made: {t.get('topic')} ({kw})")
tp = json.load(open("templates.json", encoding="utf-8"))
groups = {g["id"] for g in tp["groups"]}; tids = set()
for t in tp["templates"]:
    if t.get("id") in tids: errs.append(f"{t.get('id')}: duplicate template id")
    tids.add(t.get("id"))
    if t.get("group") not in groups: errs.append(f"{t.get('id')}: unknown template group")
    if not t.get("title") or not t.get("text"): errs.append(f"{t.get('id')}: template needs title and text")
print(f"{len(tp['templates'])} templates")
print(f"{len(d['ideas'])} ideas, {len(done)} done topics, {len(errs)} problems")
for e in errs: print(" -", e)
sys.exit(1 if errs else 0)
