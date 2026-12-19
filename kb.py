#!/usr/bin/env python3
"""kb.py - helper tools for Masari Universal Knowledge Skill libraries.

Only PDF and Word need optional packages. A library can be given in any of three forms:
  - a folder          masari-knowledge/
  - a Markdown bundle export.md   (each page starts with "=== path/file.md ===")
  - a JSON export     export.json (see note.schema.json)

Usage:
  python kb.py competitors ACTIVITY --lat LAT --lon LON (--live | --input FILE) [--out NEW.csv]
  python kb.py regions
  python kb.py feasibility (--region NAME ... | --all) [--city CITY] [--governorate NAME] [--out NEW.md]
  python kb.py search SRC QUERY [--project NAME] [--client NAME]
  python kb.py audit SRC [--project NAME] [--client NAME]
  python kb.py autolink SRC NEW.json
  python kb.py export SRC NEW.pdf|NEW.docx [--project NAME] [--client NAME]
  python kb.py validate SRC        check structure, required fields, enums, secrets
  python kb.py links    SRC        report broken links and orphan pages
  python kb.py stats    SRC        counts per folder / kind / sensitivity
  python kb.py index    SRC [OUT]  rebuild INDEX.md (print, or write to OUT)
  python kb.py convert  SRC OUT    convert between folder, .md bundle and .json
"""
import argparse
import unicodedata
import datetime
import json
import os
import re
import sys

SCHEMA = "masari-knowledge/2.0"
FOLDERS = ["00-Inbox", "01-Projects", "02-Areas", "03-Resources", "04-Archive",
           "05-People", "06-Decisions", "07-Reviews", "08-Index"]
ENUMS = {
    "type": ["note", "project", "area", "resource", "person", "decision", "review"],
    "status": ["active", "waiting", "done", "archived"],
    "kind": ["fact", "opinion", "assumption", "mixed"],
    "sensitivity": ["public", "internal", "confidential"],
}
KEYS = ["id", "title", "type", "tags", "status", "kind", "sensitivity",
        "source", "created", "updated", "links", "project", "client"]
LIST_KEYS = {"tags", "links"}
REQUIRED = ["id", "title", "folder", "type", "created", "body"]
SEP = re.compile(r"^=== (.+?) ===\s*$")
LINK = re.compile(r"\[\[([^\]|#]+)")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID = re.compile(r"^\d{8}-\d{2,}$")
SECRETS = [
    ("API key", re.compile(r"\b(sk|pk|rk)[-_][A-Za-z0-9_-]{20,}")),
    ("AWS key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("password", re.compile(r"(?i)\b(password|passwd|pwd|كلمة المرور)\s*[:=]\s*\S+")),
    ("card number", re.compile(r"\b(?:\d[ -]?){15,16}\b")),
]


# ---------- reading ----------

def clean_path(p):
    p = p.strip().replace("\\", "/").lstrip("./")
    for prefix in ("masari-knowledge/", "knowledge-library/"):
        if p.startswith(prefix):
            p = p[len(prefix):]
    return p


def parse_bundle(text):
    files, cur, buf = {}, None, []
    for line in text.splitlines():
        m = SEP.match(line)
        if m:
            if cur is not None:
                files[cur] = "\n".join(buf).strip("\n") + "\n"
            cur, buf = clean_path(m.group(1)), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        files[cur] = "\n".join(buf).strip("\n") + "\n"
    return files


def read_folder(root):
    files = {}
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in names:
            if name.endswith(".md"):
                full = os.path.join(base, name)
                rel = clean_path(os.path.relpath(full, root))
                with open(full, encoding="utf-8") as f:
                    files[rel] = f.read()
    return files


def split_front(content):
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, content
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return {}, content
    meta = {}
    for line in lines[1:end]:
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if k in LIST_KEYS:
            v = [x.strip().strip("'\"") for x in v.strip("[]").split(",") if x.strip()]
        else:
            v = v.strip("'\"")
        meta[k] = v
    return meta, "\n".join(lines[end + 1:]).strip("\n")


def files_to_export(files):
    notes, index_files = [], {}
    for path in sorted(files):
        meta, body = split_front(files[path])
        if meta.get("id"):
            note = {k: meta[k] for k in KEYS if k in meta}
            note["slug"] = os.path.basename(path)[:-3]
            note["folder"] = path.split("/")[0]
            note["body"] = body
            notes.append(note)
        else:
            index_files[path] = files[path]
    return {"schema": SCHEMA, "exported": datetime.date.today().isoformat(),
            "notes": notes, "index_files": index_files}


def export_to_files(data):
    files = dict(data.get("index_files") or {})
    for n in data.get("notes", []):
        front = ["---"]
        for k in KEYS:
            if k in n:
                v = n[k]
                front.append("%s: %s" % (k, "[" + ", ".join(v) + "]" if isinstance(v, list) else v))
        front.append("---")
        path = "%s/%s.md" % (n.get("folder", "00-Inbox"), n.get("slug") or n.get("id"))
        files[path] = "\n".join(front) + "\n\n" + n.get("body", "").strip("\n") + "\n"
    return files


def load(src):
    """Return the library as a JSON-export dict, whatever form SRC has."""
    if os.path.isdir(src):
        return files_to_export(read_folder(src))
    with open(src, encoding="utf-8") as f:
        text = f.read()
    if src.lower().endswith(".json"):
        return json.loads(text)
    return files_to_export(parse_bundle(text))


# ---------- commands ----------

def cmd_validate(data):
    errors, warnings = [], []
    if data.get("schema") != SCHEMA:
        errors.append("schema must be %r" % SCHEMA)
    notes = data.get("notes")
    if not isinstance(notes, list):
        return ["notes must be a list"], warnings
    seen_id, seen_slug = {}, {}
    for i, n in enumerate(notes):
        where = n.get("slug") or n.get("id") or "note #%d" % i
        for k in ("project", "client"):
            if k in n and (not isinstance(n[k], str) or not n[k].strip() or "\n" in n[k]):
                errors.append("%s: invalid %s" % (where, k))
        for k in REQUIRED:
            if not n.get(k):
                errors.append("%s: missing %s" % (where, k))
        if n.get("id") and not ID.match(str(n["id"])):
            errors.append("%s: id %r is not YYYYMMDD-NN" % (where, n["id"]))
        if n.get("folder") and n["folder"] not in FOLDERS:
            errors.append("%s: unknown folder %r" % (where, n["folder"]))
        for k, allowed in ENUMS.items():
            if k in n and n[k] not in allowed:
                errors.append("%s: %s=%r not in %s" % (where, k, n[k], allowed))
        for k in ("created", "updated"):
            if n.get(k) and not DATE.match(str(n[k])):
                errors.append("%s: %s=%r is not YYYY-MM-DD" % (where, k, n[k]))
        for k, seen in (("id", seen_id), ("slug", seen_slug)):
            v = n.get(k)
            if v and v in seen:
                errors.append("%s: duplicate %s %r" % (where, k, v))
            seen[v] = True
        if not n.get("source"):
            warnings.append("%s: no source" % where)
        text = "%s\n%s" % (n.get("title", ""), n.get("body", ""))
        for label, rx in SECRETS:
            if rx.search(text):
                errors.append("%s: possible %s stored in the note" % (where, label))
    return errors, warnings


def targets_of(n):
    out = set(n.get("links") or [])
    out.update(m.strip() for m in LINK.findall(n.get("body", "")))
    return out


def cmd_links(data):
    notes = data.get("notes", [])
    known = {}
    for n in notes:
        for key in (n.get("slug"), n.get("id")):
            if key:
                known[key] = n
    broken, linked = [], set()
    for n in notes:
        me = n.get("slug") or n.get("id")
        for t in sorted(targets_of(n)):
            if t in known:
                linked.add(me)
                linked.add(known[t].get("slug") or known[t].get("id"))
            else:
                broken.append("%s -> [[%s]]" % (me, t))
    orphans = [n.get("slug") or n.get("id") for n in notes
               if (n.get("slug") or n.get("id")) not in linked and n.get("type") != "review"]
    return broken, orphans


def cmd_stats(data):
    notes = data.get("notes", [])
    lines = ["notes: %d" % len(notes)]
    for field in ("folder", "kind", "sensitivity", "status"):
        counts = {}
        for n in notes:
            counts[n.get(field, "-")] = counts.get(n.get(field, "-"), 0) + 1
        lines.append("%s: %s" % (field, ", ".join("%s=%d" % kv for kv in sorted(counts.items()))))
    return lines


def first_line(body):
    for line in body.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            return line.lstrip("- ")[:90]
    return ""


def cmd_index(data):
    rows = ["# INDEX", "",
            "| id | title | folder | type | tags | status | sensitivity | updated | description |",
            "|---|---|---|---|---|---|---|---|---|"]
    for n in sorted(data.get("notes", []), key=lambda x: (x.get("folder", ""), x.get("id", ""))):
        rows.append("| %s | [[%s]] %s | %s | %s | %s | %s | %s | %s | %s |" % (
            n.get("id", ""), n.get("slug") or n.get("id"), n.get("title", ""),
            n.get("folder", ""), n.get("type", ""), ", ".join(n.get("tags") or []),
            n.get("status", ""), n.get("sensitivity", ""),
            n.get("updated") or n.get("created", ""),
            first_line(n.get("body", "")).replace("|", "/")))
    return "\n".join(rows) + "\n"


def cmd_convert(data, out):
    if out.lower().endswith(".json"):
        with open(out, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
    elif out.lower().endswith(".md"):
        files = export_to_files(data)
        with open(out, "w", encoding="utf-8") as f:
            f.write("\n".join("=== %s ===\n%s" % (p, files[p].rstrip("\n") + "\n") for p in sorted(files)))
    else:
        files = export_to_files(data)
        for folder in FOLDERS:
            os.makedirs(os.path.join(out, folder), exist_ok=True)
        for p, content in files.items():
            full = os.path.join(out, *p.split("/"))
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", encoding="utf-8") as f:
                f.write(content)


# Small offline concept vocabulary. Keep IDs and scope filters exact.
CONCEPTS = """
حماية امن امان security privacy خصوصية
اداء سرعة performance speed
متجر تسوق shop store ecommerce
حجوزات حجز booking reservations
تكلفة سعر كلفة price cost
عميل زبون client customer
تخزين cache caching
صوتية صوت audio voice
"""
ALIASES = {word: row.split()[0] for row in CONCEPTS.splitlines() for word in row.split()}
STOP = set("في من عن مع على الى ان هذا هذه ما هو هي او و كيف the a in of and".split())


def normalize(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    text = re.sub("[أإآٱ]", "ا", text).replace("ى", "ي")
    return re.sub("[ـً-ْٰ]", "", text)


def terms(text):
    result = set()
    for word in re.findall(r"\w+", normalize(text)):
        if word.startswith("ال") and len(word) > 4:
            word = word[2:]
        if word not in STOP:
            result.add(ALIASES.get(word, word))
    return result


def search(notes, query):
    words = terms(query)
    if not words:
        raise ValueError("Enter a meaningful query")
    hits = []
    for n in notes:
        labels = n.get("tags", []) + [n.get(k, "") for k in ("client", "project", "slug", "id")]
        score = sum(weight * len(words & terms(value)) for weight, value in
                    [(5, n["title"]), (3, " ".join(labels)), (1, n["body"])])
        if score:
            hits.append((score, n))
    return sorted(hits, key=lambda hit: (-hit[0], hit[1]["id"]))


def facts(body):
    result = {}
    for line in body.splitlines():
        key, sep, value = line.partition(":")
        key = normalize(key.strip(" -*#"))
        if sep and key and value.strip() and not value.startswith("//"):
            result[key] = normalize(value.strip())
    return result


def inspect_pairs(notes):
    prepared = []
    for n in notes:
        body = " ".join(n["body"].split())
        keywords = terms(n["title"] + " " + " ".join(n.get("tags", [])))
        scope = tuple(n.get(k) for k in ("client", "project", "sensitivity"))
        prepared.append((n, body, terms(body), keywords, scope, facts(body)))
    for a, body, words, keys, scope, values in prepared:
        for b, other, tokens, labels, context, fields in prepared:
            if a["id"] >= b["id"] or scope != context:
                continue
            common = keys & labels
            if body == other or (len(words & tokens) >= 6 and
                                 len(words & tokens) >= .85 * len(words | tokens)):
                yield "duplicate", a, b, []
                continue
            conflicts = sorted(k for k in values.keys() & fields.keys() if values[k] != fields[k])
            if conflicts and (common or a.get("project") or a.get("client")):
                yield "possible-conflict", a, b, conflicts
            elif len(common) >= 2 or (common and a.get("project")):
                yield "related", a, b, sorted(common)


def link_pair(a, b):
    for src, dst in [(a, b), (b, a)]:
        slug = dst.get("slug") or dst["id"]
        if not targets_of(src).intersection([slug, dst["id"]]):
            src.setdefault("links", []).append(slug)
            src["body"] = src["body"].rstrip() + "\n\n[[" + slug + "]]"
            src["updated"] = datetime.date.today().isoformat()


def document(notes, out):
    import html
    sections = [(n["title"], " · ".join(n[k] for k in
                 ("id", "project", "client", "sensitivity") if n.get(k)), n["body"]) for n in notes]
    if out.lower().endswith(".pdf"):
        from weasyprint import HTML
        markup = """<meta charset="utf-8"><style>
        @page {size:A4; margin:22mm; @bottom-center {content:counter(page)}}
        body {font:12pt "Noto Sans Arabic",sans-serif; color:#203145}
        h2 {color:#006960; border-bottom:1px solid #91bdb6; break-after:avoid}
        p {white-space:pre-wrap; overflow-wrap:anywhere}
        small {color:#456378}</style>"""
        for title, info, body in sections:
            markup += '<h2 dir="auto">%s</h2><small>%s</small><p dir="auto">%s</p>' % tuple(
                map(html.escape, (title, info, body)))
        payload = HTML(string=markup).write_pdf()
    elif out.lower().endswith(".docx"):
        from docx import Document
        from docx.oxml import OxmlElement
        from io import BytesIO
        doc = Document()
        for title, info, body in sections:
            for line, style in [(title, "Heading 1"), (info, "Caption"), (body, "Normal")]:
                p = doc.add_paragraph(line, style)
                if re.search("[ء-ي]", line):
                    p._p.get_or_add_pPr().append(OxmlElement("w:bidi"))
        stream = BytesIO()
        doc.save(stream)
        payload = stream.getvalue()
    else:
        raise ValueError("Use .pdf or .docx")
    with open(out, "xb") as f:
        f.write(payload)


REGIONS = ("الرياض", "مكة المكرمة", "المدينة المنورة", "القصيم", "المنطقة الشرقية",
           "عسير", "تبوك", "حائل", "الحدود الشمالية", "جازان", "نجران", "الباحة", "الجوف")


def region_name(value):
    name = normalize(value.strip())
    if name.startswith("منطقة "):
        name = name.split(" ", 1)[1]
    if name == "الشرقية":
        return "المنطقة الشرقية"
    for region in REGIONS:
        if name == normalize(region):
            return region
    raise argparse.ArgumentTypeError("اختر منطقة إدارية من قائمة kb.py regions")


def feasibility(argv):
    parser = argparse.ArgumentParser(prog="kb.py feasibility")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--region", type=region_name, action="append")
    group.add_argument("--all", action="store_true")
    parser.add_argument("--city")
    parser.add_argument("--governorate")
    parser.add_argument("--out", type=str)
    args = parser.parse_args(argv)
    regions = REGIONS if args.all else list(dict.fromkeys(args.region))
    if len(regions) > 1 and (args.city or args.governorate):
        parser.error("حدّد المدينة والمحافظة لمنطقة واحدة فقط")
    columns = ["المنطقة", "المحافظة", "المدينة", "نطاق العملاء", "الطلب السنوي", "المنافسون",
               "الإيجار السنوي", "الأجور السنوية", "النقل السنوي", "التراخيص", "الموسمية",
               "نقطة التعادل", "صافي القيمة الحالية", "المصدر والتاريخ"]
    lines = ["# دراسة الجدوى | مقارنة المواقع في المملكة العربية السعودية", "",
             "المشروع … · سنة الأساس … · العملة ريال سعودي · أفق الدراسة … · معدل الخصم …", "",
             "وثّق كل رقم بمصدر وتاريخ أو سمّه افتراضًا. الخانات الفارغة بيانات غير متاحة وليست أصفارًا.", "",
             "| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)]
    for region in regions:
        cells = [region, args.governorate or "", args.city or ""] + [""] * (len(columns) - 3)
        lines.append("| " + " | ".join(" ".join(c.split()).replace("|", r"\|") for c in cells) + " |")
    lines.extend(["", "## التوصية", "قارن حساسية النتائج للطلب والإيجار قبل ترجيح موقع."])
    if args.out:
        try:
            with open(args.out, "x", encoding="utf-8") as out:
                print("\n".join(lines), file=out)
        except OSError as exc:
            parser.error(str(exc))
    else:
        print("\n".join(lines))
    return 0


def knowledge_command(argv):
    cmd = argv[1]
    parser = argparse.ArgumentParser(prog="kb.py " + cmd)
    parser.add_argument("src")
    if cmd == "search":
        parser.add_argument("query")
    if cmd in ("autolink", "export"):
        parser.add_argument("out")
    if cmd != "autolink":
        parser.add_argument("--client")
        parser.add_argument("--project")
    args = parser.parse_args(argv[2:])
    data = load(args.src)
    errors, _ = cmd_validate(data)
    if errors:
        raise ValueError("\n".join(errors))
    notes = [n for n in data["notes"] if all(getattr(args, k, None) in (None, n.get(k))
                                           for k in ("client", "project"))]
    if cmd == "search":
        for score, n in search(notes, args.query):
            print(score, n["id"], n["title"])
    elif cmd == "export":
        if not notes:
            raise ValueError("No matching notes")
        document(notes, args.out)
    else:
        for kind, a, b, reasons in inspect_pairs(notes):
            if cmd == "audit":
                print(kind, a["id"], b["id"], *reasons)
            elif kind == "related":
                link_pair(a, b)
        if cmd == "autolink":
            if not args.out.lower().endswith(".json"):
                raise ValueError("Choose a new .json file")
            data["exported"] = datetime.date.today().isoformat()
            with open(args.out, "x", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
    return 0


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    if argv[1:2] == ["competitors"]:
        import competitors
        return competitors.main(argv[2:])
    if argv[1:] == ["regions"]:
        print("\n".join(REGIONS))
        return 0
    if argv[1:2] == ["feasibility"]:
        return feasibility(argv[2:])
    if len(argv) > 1 and argv[1] in ("search", "audit", "autolink", "export"):
        try:
            return knowledge_command(argv)
        except (ValueError, OSError, ImportError) as exc:
            print("ERROR:", exc, file=sys.stderr)
            return 1
    if len(argv) < 3 or argv[1] not in ("validate", "links", "stats", "index", "convert"):
        print(__doc__)
        return 2
    cmd, data = argv[1], load(argv[2])
    if cmd == "validate":
        errors, warnings = cmd_validate(data)
        for w in warnings:
            print("warning:", w)
        for e in errors:
            print("ERROR:", e)
        print("%d notes, %d errors, %d warnings" % (len(data.get("notes", [])), len(errors), len(warnings)))
        return 1 if errors else 0
    if cmd == "links":
        broken, orphans = cmd_links(data)
        for b in broken:
            print("broken:", b)
        for o in orphans:
            print("orphan:", o)
        print("%d broken links, %d orphan pages" % (len(broken), len(orphans)))
        return 1 if broken else 0
    if cmd == "stats":
        print("\n".join(cmd_stats(data)))
        return 0
    if cmd == "index":
        text = cmd_index(data)
        if len(argv) > 3:
            with open(argv[3], "w", encoding="utf-8") as f:
                f.write(text)
        else:
            print(text)
        return 0
    if len(argv) < 4:
        print("convert needs OUT")
        return 2
    cmd_convert(data, argv[3])
    print("written:", argv[3])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
