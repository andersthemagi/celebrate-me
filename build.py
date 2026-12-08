#!/usr/bin/env python3
"""Build the celebrate page from a data file, the same way every time.

  python3 build.py data.json            check, work out the type, write the page, open it
  python3 build.py data.json --no-open  the same, without opening a browser
  python3 build.py data.json --check    check only
  python3 build.py --types              list the types a win can be tagged with

Needs Python 3.8 or later and nothing else. The data format is described in
the comment above the JSON block in award.html.
"""
import argparse, base64, datetime, json, pathlib, re, sys, webbrowser

HERE = pathlib.Path(__file__).resolve().parent
SPANS = {  # span: (most wins, lead on the page, lead on the card)
    "48h": (4, "These two days you were", "These two days I was"),
    "week": (8, "This week you were", "This week I was"),
    "month": (12, "This month you were", "This month I was"),
    "year": (20, "This year you were", "This year I was"),
    "custom": (20, "Lately you were", "Lately I was"),
}
KINDS = {"work", "learning", "people", "life"}
DATE = re.compile(r"^(logged )?\d{4}-\d{2}-\d{2}$")
QUESTIONS = ["Pick one win from this page. Tell me what happened and what it was like.",
             "What or who made it possible?"]
# Words that should not reach a public card without the user choosing them.
SENSITIVE = re.compile(
    r"[$€£]|\b\d+ ?k\b|\bsalar|\binvoice|\bfactura|\bdebt|\bdeuda|\bbankrupt|\bloan\b|\braise\b|"
    r"\bdiagnos|\boncolog|\bcancer\b|\bc[aá]ncer\b|\bchemo|\bquimio|\btherap|\bterapia|\bsurgery\b|\bcirug|\bdepress|\bdepresi|"
    r"\banxiety\b|\bansiedad\b|\brehab|\bsober|\bhiv\b|\bvih\b|\bpregnan|\bembaraz|\bmiscarr|"
    r"\bdivorc|\bcustody\b|\bcustodia\b|\bvisa\b|\bvisado\b|\bpermit\b|\bpermiso de residencia|\basylum\b|\basilo\b|"
    r"\bimmigra|\binmigra|\bmigrant|\brefugee|\bcitizenship\b|\blawsuit|\bdemanda\b|\blawyer\b|\babogad|\bcourt\b|\bjuzgado\b", re.I)
# Comparing the user with other people is refused on the card.
RANKING = re.compile(
    r"\btop \d+ ?(%|percent)|\bpercentile\b|\b(beat|ahead of|better than|more than|outperform\w*|outranked?)\b[^.]{0,20}\d+ ?(%|percent)|"
    r"\bbetter than \d+|\bahead of (most|everyone)|\b(mejor|m[aá]s) que el \d+|\b(few|hardly any|almost no) ?(people|others|one)\b|\bpoc[ao]s (personas|lo)\b", re.I)


def embed_photo(sh, base):
    """Turn share.photo, a path to an image, into data the page can carry. Returns an error or None."""
    src = sh.get("photo")
    if not src or src.startswith("data:image/"):
        return None
    kinds = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".webp": "webp"}
    path = pathlib.Path(src).expanduser()
    path = path if path.is_absolute() else base / path
    if path.suffix.lower() not in kinds:
        return f"share.photo: '{src}' must be a .jpg, .png or .webp file"
    if not path.is_file():
        return f"share.photo: no file at {path}"
    if path.stat().st_size > 3_000_000:
        return f"share.photo: {path.name} is over 3 MB; use a smaller copy"
    sh["photo"] = f"data:image/{kinds[path.suffix.lower()]};base64," + base64.b64encode(path.read_bytes()).decode()
    return None


def real_date(text):
    try:
        datetime.date.fromisoformat(text)
        return True
    except (TypeError, ValueError):
        return False


def shape(d):
    """Plain-word errors when a value has the wrong JSON type. Runs before everything else."""
    if not isinstance(d, dict):
        return ["the file must hold one JSON object: { ... }"]
    err = []
    want = {"award": dict, "type": dict, "share": dict, "labels": dict, "wins": list, "numbers": list,
            "patterns": list, "readings": list, "questions": list, "span": str, "lang": str}
    said = {dict: "an object { ... }", list: "a list [ ... ]", str: "text in quotes"}
    for k, t in want.items():
        if d.get(k) is not None and not isinstance(d[k], t):
            err.append(f"{k}: must be {said[t]}")
    for k in ("wins", "numbers", "patterns", "readings"):
        for i, x in enumerate(d[k] if isinstance(d.get(k), list) else [], 1):
            if not isinstance(x, dict):
                err.append(f"{k}[{i}]: must be an object {{ ... }}")
            elif k == "wins" and x.get("context") is not None and not isinstance(x["context"], dict):
                err.append(f"wins[{i}].context: must be an object {{ ... }}")
            elif k == "patterns" and x.get("evidence") is not None and not isinstance(x["evidence"], list):
                err.append(f"patterns[{i}].evidence: must be a list [ ... ]")
    sh = d.get("share")
    if isinstance(sh, dict):
        if sh.get("stats") is not None and (not isinstance(sh["stats"], list) or not all(isinstance(x, dict) for x in sh["stats"])):
            err.append("share.stats: must be a list of { \"value\": ..., \"label\": ... }")
        for k in ("tag", "title", "quote", "photo", "fact", "thanks", "footer", "alt", "lead"):
            if sh.get(k) is not None and not isinstance(sh[k], str):
                err.append(f"share.{k}: must be text in quotes (use \"\" for none)")
    return err


def load_types():
    return json.loads((HERE / "types.json").read_text(encoding="utf-8"))


def icons(template, types=()):
    block = re.search(r"var ICONS = \{(.*?)\n\s*\};", template, re.S)
    drawn = set(re.findall(r"^\s*(\w+): '", block.group(1), re.M)) if block else set()
    return drawn | {t["icon"] for t in types if t.get("svg")}


def check(d, types, icon_keys):
    """Return (errors, warnings). Errors stop the build."""
    err, warn = [], []
    keys = {t["key"] for t in types}

    def need(obj, field, where):
        if not isinstance(obj.get(field), str) or not obj[field].strip():
            err.append(f"{where}: '{field}' is missing or empty")

    if not isinstance(d.get("name"), str):
        err.append("name: give the first name, or \"\" to leave it off")
    need(d, "period", "top level")
    span = d.get("span", "custom")
    if span not in SPANS:
        err.append(f"span: '{span}' is not one of {', '.join(SPANS)}")
        span = "custom"
    award = d.get("award") or {}
    for f in ("title", "for", "date"):
        need(award, f, "award")
    if isinstance(award.get("date"), str) and not real_date(award["date"]):
        err.append("award.date: use a real date as YYYY-MM-DD")

    wins = d.get("wins") or []
    if not wins:
        err.append("wins: at least one win is needed")
    if len(wins) > SPANS[span][0]:
        warn.append(f"wins: {len(wins)} wins for span '{span}'; the most that reads well is {SPANS[span][0]}")
    awarded = untagged = 0
    for i, w in enumerate(wins, 1):
        at = f"wins[{i}]"
        for f in ("date", "text", "source"):
            need(w, f, at)
        if isinstance(w.get("date"), str) and not (DATE.match(w["date"]) and real_date(w["date"][-10:])):
            err.append(f"{at}.date: use YYYY-MM-DD or 'logged YYYY-MM-DD'")
        src = str(w.get("source", ""))
        if re.match(r"\s*(calendar|calendario)\b", src, re.I) and not re.search(r";|you told me|me dijiste|email|correo|notes?\b|notas?\b|chat", src, re.I):
            warn.append(f"{at}: the only record is a calendar entry, which shows a plan, not that it happened. Add a second record or the user's word, or drop the win")
        if not w.get("type"):
            untagged += 1
        if w.get("kind") not in KINDS:
            err.append(f"{at}.kind: must be one of {', '.join(sorted(KINDS))}")
        if w.get("type") is not None and w["type"] not in keys:
            err.append(f"{at}.type: '{w['type']}' is not in types.json (run --types)")
        if w.get("icon") is not None and w["icon"] not in icon_keys:
            err.append(f"{at}.icon: '{w['icon']}' is not an icon in award.html")
        awarded += 1 if w.get("award") else 0
        c = w.get("context")
        if c is not None:
            for f in ("text", "quote", "publisher", "year", "url"):
                need(c, f, f"{at}.context")
            if re.match(r"\s*(\d|In \d{4}\b|En \d{4}\b)", str(c.get("text", ""))):
                warn.append(f"{at}.context.text opens with the statistic: start with what the person did")
            if not str(c.get("url", "")).startswith(("http://", "https://")):
                err.append(f"{at}.context.url: must be the address of the page you opened")
    if wins and untagged == len(wins):
        warn.append("no win has a \"type\": tag the ones that plainly fit a badge (python3 build.py --types)")
    if awarded != 1:
        err.append(f"wins: exactly one win carries \"award\": true (found {awarded})")

    for where, items in (("numbers", d.get("numbers") or []), ("share.stats", (d.get("share") or {}).get("stats") or [])):
        for i, n in enumerate(items, 1):
            if str(n.get("value", "")).strip() in ("1", "one", "uno", "una"):
                warn.append(f"{where}[{i}]: a count of one is not a number. Drop it")
            elif not re.search(r"\d", str(n.get("value", ""))):
                err.append(f"{where}[{i}]: '{n.get('value')}' is a name, not a number. Every value needs a figure in it (\"21 km\", \"2:14\"); drop this one or use a figure from the records")
            if re.search(r"\b(wins?|entries|items|things|logros|cosas) (logged|counted|recorded|found|registrad[oa]s)\b", str(n.get("label", "")), re.I):
                warn.append(f"{where}[{i}]: '{n.get('label')}' counts records, not something done. Name the thing done instead")
    for name, most in (("numbers", 4), ("patterns", 3), ("readings", 3)):
        if len(d.get(name) or []) > most:
            err.append(f"{name}: at most {most}")
    for i, p in enumerate(d.get("patterns") or [], 1):
        need(p, "text", f"patterns[{i}]")
        if len(p.get("evidence") or []) < 3:
            err.append(f"patterns[{i}]: a pattern needs at least 3 records as evidence")
    for i, r in enumerate(d.get("readings") or [], 1):
        for f in ("win", "took", "says"):
            need(r, f, f"readings[{i}]")
    if "questions" in d and len(d["questions"]) != 2:
        err.append("questions: exactly two")
    if d.get("lang", "en") != "en" and not d.get("labels"):
        warn.append("lang is not 'en' but 'labels' is missing, so page labels stay in English")
    if d.get("lang", "en") != "en":
        for k in ("youWere", "cardLead", "also", "earned", "makeYours"):
            if k not in (d.get("labels") or {}):
                warn.append(f"labels.{k} is missing, so that text stays in English")
        if d.get("share") is not None and not d["share"].get("footer"):
            warn.append("share.footer is empty: say in the page's language that AI made the card")

    sh = d.get("share")
    if sh is not None:
        need(sh, "title", "share")
        if len(sh.get("stats") or []) > 4:
            err.append("share.stats: at most 4")
        if re.match(r"\s*(\d|In \d{4}\b|En \d{4}\b)", sh.get("fact") or ""):
            warn.append("share.fact opens with the statistic: start with what the person did, then the figure")
        if len(sh.get("quote") or "") > 160:
            warn.append(f"share.quote: {len(sh['quote'])} characters; pick one sentence under 160 so it reads at feed size")
        if len(sh.get("alt") or "") > 250:
            err.append(f"share.alt: {len(sh['alt'])} characters; keep it under 250")
        public = " ".join(str(v) for v in share_lines(sh).values())
        hit = SENSITIVE.search(public)
        if hit:
            warn.append(f"share: '{hit.group(0)}' looks like money, health or legal detail. "
                        "Keep it only if the user chose those words for the public card.")
        if RANKING.search(public):
            err.append("share: no percentile or ranking against other people on the card")

    if "Example only" in json.dumps(d) or "Exact sentence from the source" in json.dumps(d) or "Their own sentence, exactly" in json.dumps(d):
        err.append("template example text is still in the data; replace or remove it")
    return err, warn


def pick_type(d, types):
    """Most-tagged type wins; it needs 3 wins. Ties go to the award win's type, then to types.json order."""
    counts = {}
    for w in d["wins"]:
        if w.get("type"):
            counts[w["type"]] = counts.get(w["type"], 0) + 1
    order = [t["key"] for t in types]
    award_type = next((w.get("type") for w in d["wins"] if w.get("award")), None)
    ranked = sorted(counts, key=lambda k: (-counts[k], k != award_type, order.index(k)))
    if not ranked or counts[ranked[0]] < 3:
        return None, None, counts
    runner = ranked[1] if len(ranked) > 1 and counts[ranked[1]] >= 2 else None
    return ranked[0], runner, counts


def share_lines(sh):
    lines = {"Quote": sh.get("quote") or "", "Name tag": sh.get("tag", ""),
             "Badge": f"{sh.get('lead', '')} {sh['type']}".strip() if sh.get("type") else "",
             "Banner": sh.get("title", "")}
    for i, s in enumerate(sh.get("stats") or [], 1):
        lines[f"Number {i}"] = f"{s.get('value', '')} {s.get('label', '')}"
    lines["Other badges"] = ", ".join(b.get("name", "") for b in sh.get("also") or [])
    lines.update({"Fact": sh.get("fact", ""), "Thanks": sh.get("thanks", ""), "Footer": sh.get("footer", "")})
    return {k: v for k, v in lines.items() if v}


def build(d, types):
    """Fill in everything the page needs that can be worked out from the data."""
    by_key = {t["key"]: t for t in types}
    span = d.get("span", "custom")
    labels = d.get("labels") or {}
    english = d.get("lang", "en") == "en"
    # Other languages word the two leads themselves, in labels.youWere and labels.cardLead.
    page_lead = SPANS[span][1] if english else labels.get("youWere", SPANS[span][1])
    card_lead = SPANS[span][2] if english else labels.get("cardLead", SPANS[span][2])
    top, runner, counts = pick_type(d, types)
    given = d.get("type") or {}
    if top:
        t = by_key[top]
        d["type"] = {
            "lead": given.get("lead") or page_lead, "name": t["name"], "icon": t["icon"],
            "line": given.get("line", ""),
            "evidence": [f"{w['text'].rstrip('.')} ({w['source']})" for w in d["wins"] if w.get("type") == top][:3],
        }
        if runner:
            d["type"]["runnerUp"] = by_key[runner]["name"]
    else:
        d.pop("type", None)
    order = [t["key"] for t in types]
    others = sorted((k for k in counts if k != top), key=lambda k: (-counts[k], order.index(k)))[:4]
    d["badges"] = [{"name": by_key[k]["name"], "icon": by_key[k]["icon"]} for k in others]
    d["icons"] = {t["icon"]: t["svg"] for t in types if t.get("svg")}
    for w in d.get("wins") or []:  # a win with a type and no icon of its own wears the type's icon
        if not w.get("icon") and w.get("type") in by_key:
            w["icon"] = by_key[w["type"]]["icon"]
    d.setdefault("questions", QUESTIONS)
    sh = d.get("share")
    if sh is not None:
        if top:
            sh.setdefault("type", d["type"]["name"])
            sh.setdefault("icon", d["type"]["icon"])
            sh.setdefault("lead", card_lead)
        else:
            sh["type"] = ""
            sh.pop("lead", None)
        sh.setdefault("also", d["badges"])
        if english:
            sh.setdefault("footer", "Made with AI from my own records")
    return top, runner, counts


def main():
    ap = argparse.ArgumentParser(description="Build the celebrate page from a data file.")
    ap.add_argument("data", nargs="?", help="the JSON data file")
    ap.add_argument("--out", help="where to write the page (default: celebrate-<today>.html next to the data file)")
    ap.add_argument("--no-open", action="store_true", help="do not open the page in a browser")
    ap.add_argument("--check", action="store_true", help="check the data and stop")
    ap.add_argument("--types", action="store_true", help="list the types and icons")
    ap.add_argument("--labels", action="store_true", help="print the page labels, to translate")
    a = ap.parse_args()

    types = load_types()
    template = (HERE / "award.html").read_text(encoding="utf-8")
    icon_keys = icons(template, types)
    for t in types:
        if t["icon"] not in icon_keys:
            print(f"ERROR  types.json: '{t['key']}' uses icon '{t['icon']}', which is not drawn. Add an \"svg\" to that type or pick one of: {', '.join(sorted(icon_keys))}")
            return 1
    if a.types:
        for t in types:
            print(f"{t['key']:<13} {t['name']:<18} {t['counts']}")
        print("\nIcons:", ", ".join(sorted(icon_keys)))
        return 0
    if a.labels:
        print(re.search(r"var LABELS = (\{.*?\n  \});", template, re.S).group(1))
        return 0
    if not a.data:
        ap.error("give the data file, or --types")

    try:
        d = json.loads(pathlib.Path(a.data).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR  cannot read {a.data}: {e}")
        return 1

    err = shape(d)
    warn = []
    if not err and d.get("share"):
        bad = embed_photo(d["share"], pathlib.Path(a.data).resolve().parent)
        if bad:
            err.append(bad)
    if not err:
        err, warn = check(d, types, icon_keys)
    for w in warn:
        print("WARN  ", w)
    for e in err:
        print("ERROR ", e)
    if err:
        print(f"\n{len(err)} problem(s). Fix the data file and run this again; no page was written.")
        return 1

    top, runner, counts = build(d, types)
    tally = ", ".join(f"{k} {v}" for k, v in sorted(counts.items(), key=lambda kv: -kv[1])) or "no wins tagged"
    if top:
        print(f"Type: {d['type']['name']} ({tally})" + (f"; runner-up {d['type']['runnerUp']}" if runner else ""))
        if not d["type"]["line"]:
            print("WARN   type.line is empty: add one sentence on what the type means for this person")
    else:
        print(f"Type: none, no type has 3 wins ({tally})")
    if d.get("share"):
        print("\nPublic card text, exactly as it will show:")
        for k, v in share_lines(d["share"]).items():
            print(f"  {k}: {v}")
    if a.check:
        print("\nData is fine.")
        return 0

    payload = json.dumps(d, ensure_ascii=False, indent=2).replace("</", "<\\/")
    page, n = re.subn(r'(<script id="data" type="application/json">).*?(</script>)',
                      lambda m: m.group(1) + "\n" + payload + "\n" + m.group(2), template, count=1, flags=re.S)
    if n != 1:
        print("ERROR  award.html has no data block; download the skill again")
        return 1
    out = pathlib.Path(a.out) if a.out else pathlib.Path(a.data).resolve().parent / f"celebrate-{datetime.date.today()}.html"
    out.write_text(page, encoding="utf-8")
    print(f"\nPage: {out.resolve()}")
    if not a.no_open:
        webbrowser.open(out.resolve().as_uri())
    return 0


if __name__ == "__main__":
    sys.exit(main())
