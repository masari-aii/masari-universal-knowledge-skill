"""Find candidate competitors around a site using Overpass or a saved OSM response."""
import argparse
import csv
import datetime
import json
import math
import re
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://overpass-api.de/api/interpreter"
CATEGORIES = {
    "مقهى": "amenity=cafe", "مطعم": "amenity=restaurant",
    "وجبات سريعة": "amenity=fast_food", "صيدلية": "amenity=pharmacy",
    "عيادة": "amenity=clinic", "مخبز": "shop=bakery",
    "سوبرماركت": "shop=supermarket", "بقالة": "shop=convenience",
    "فندق": "tourism=hotel", "نادي رياضي": "leisure=fitness_centre",
    "صالون": "shop=hairdresser", "مغسلة": "shop=laundry",
}


def category(value):
    tag = CATEGORIES.get(value.strip(), value.strip())
    if not re.fullmatch(r"(amenity|shop|tourism|leisure|office|craft)=[a-z0-9_]+", tag):
        raise argparse.ArgumentTypeError("اختر نشاطًا من القائمة أو وسمًا مثل shop=books")
    return tag


def fetch(tags, lat, lon, radius):
    selectors = "".join(f"nwr[{tag}](around:{radius},{lat},{lon});" for tag in tags)
    query = "[out:json][timeout:25];(" + selectors + ");out center;"
    request = Request(API + "?" + urlencode({"data": query}),
                      headers={"User-Agent": "MasariKnowledge/3.1 (github.com/masari-aii/masari-universal-knowledge-skill)"})
    with urlopen(request, timeout=35) as response:
        return json.load(response)


def distance(lat, lon, y, x):
    a = math.sin(math.radians(y - lat) / 2) ** 2
    a += math.cos(math.radians(lat)) * math.cos(math.radians(y)) * math.sin(math.radians(x - lon) / 2) ** 2
    return 12742000 * math.asin(math.sqrt(min(a, 1)))


def discover(data, primary, alternatives, lat, lon, radius):
    if not isinstance(data, dict) or data.get("remark") or not isinstance(data.get("elements"), list):
        raise ValueError("استجابة Overpass ناقصة أو غير صالحة")
    rows = {}
    for item in data["elements"]:
        tags = item.get("tags", {})
        match = next((t for t in [primary, *alternatives]
                      if tags.get(t.split("=")[0]) == t.split("=")[1]), None)
        if not match:
            continue
        point = item.get("center", item)
        y, x = float(point["lat"]), float(point["lon"])
        if not (-90 <= y <= 90 and -180 <= x <= 180):
            raise ValueError("إحداثيات غير صالحة")
        meters = distance(lat, lon, y, x)
        if meters > radius:
            continue
        kind, number = item["type"], int(item["id"])
        if kind not in ("node", "way", "relation") or number <= 0:
            raise ValueError("معرّف خريطة غير صالح")
        name = tags.get("name:ar") or tags.get("name") or tags.get("name:en") or "غير مسمى"
        url = f"https://www.openstreetmap.org/{kind}/{number}"
        if data.get("synthetic"):
            url = f"مثال وهمي {kind}/{number}"
        rows[url] = (round(meters), name, "مباشر محتمل" if match == primary else "بديل محتمل",
                     match, y, x, url)
    return sorted(rows.values())


def safe_cell(value):
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def main(argv):
    parser = argparse.ArgumentParser(prog="kb.py competitors", description=" · ".join(CATEGORIES))
    parser.add_argument("activity", type=category)
    parser.add_argument("--alternative", type=category, action="append", default=[])
    parser.add_argument("--lat", type=float, required=True)
    parser.add_argument("--lon", type=float, required=True)
    parser.add_argument("--radius", type=int, default=2000, help="meters, 1–10000")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--live", action="store_true", help="Send coordinates and tags to Overpass")
    source.add_argument("--input", help="Offline Overpass JSON with node coordinates and way/relation centers")
    parser.add_argument("--out", help="New CSV file")
    args = parser.parse_args(argv)
    if not (-90 <= args.lat <= 90 and -180 <= args.lon <= 180 and 1 <= args.radius <= 10000):
        parser.error("تحقق من الإحداثيات ونصف القطر بالمتر")
    site = args.lat, args.lon, args.radius
    try:
        if args.live:
            data = fetch([args.activity, *args.alternative], *site)
        else:
            with open(args.input, encoding="utf-8-sig") as stream:
                data = json.load(stream)
        rows = discover(data, args.activity, args.alternative, *site)
        stamp = data.get("osm3s", {}).get("timestamp_osm_base") or "غير متاح"
        today = datetime.date.today().isoformat()
        print(f"سجلات مرشحة ضمن {args.radius} م: {len(rows)} · تاريخ التحليل {today} · تاريخ البيانات {stamp}")
        attribution = ("بيانات تجريبية وهمية" if data.get("synthetic") else
                       "© OpenStreetMap contributors https://www.openstreetmap.org/copyright")
        print(attribution)
        print("تحقق من الفروع وحالة التشغيل. قد تكون التغطية ناقصة أو تتكرر المنشأة بأكثر من معرّف.")
        header = ["المسافة بالمتر", "الاسم", "التصنيف", "النشاط", "خط العرض", "خط الطول", "المصدر"]
        if args.out:
            with open(args.out, "x", encoding="utf-8-sig", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(header + ["تاريخ بيانات الخريطة", "تاريخ التحليل", "الإسناد"])
                for row in rows:
                    writer.writerow([*map(safe_cell, row), safe_cell(stamp), today,
                                     attribution])
        else:
            writer = csv.writer(sys.stdout, delimiter="\t")
            writer.writerow(header)
            writer.writerows(rows)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.error(f"{exc} · استخدم --input مع ملف Overpass JSON صالح عند تعذر الاتصال")
    return 0
