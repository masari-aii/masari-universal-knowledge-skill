import contextlib
import csv
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import competitors
import kb

SAMPLE = Path("skills/feasibility-study/example-overpass.json")
ARGS = ["kb.py", "competitors", "مقهى", "--lat", "24.7136", "--lon", "46.6753",
        "--radius", "500", "--alternative", "مخبز"]


class CompetitorTests(unittest.TestCase):
    def test_csv(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            out = Path(folder) / "result.csv"
            args = ARGS + ["--input", str(SAMPLE), "--out", str(out)]
            self.assertEqual(kb.main(args), 0)
            with out.open(encoding="utf-8-sig") as stream:
                header, cafe, bakery = csv.reader(stream)
            self.assertEqual(cafe[:3], ["44", "مقهى تجريبي أ", "مباشر محتمل"])
            self.assertEqual(bakery[2], "بديل محتمل")
            self.assertEqual(len(header), len(bakery))
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                kb.main(args)

    def test_query(self):
        with patch("competitors.urlopen", return_value=io.BytesIO(SAMPLE.read_bytes())) as call:
            with contextlib.redirect_stdout(io.StringIO()) as output:
                kb.main(ARGS + ["--live"])
            request = call.call_args.args[0]
            query = parse_qs(urlsplit(request.full_url).query)["data"][0]
            self.assertIn("nwr[amenity=cafe](around:500,24.7136,46.6753)", query)
            self.assertIn("nwr[shop=bakery]", query)
            self.assertIn("مخبز تجريبي", output.getvalue())

    def test_invalid_requests(self):
        with patch("competitors.urlopen") as call, contextlib.redirect_stderr(io.StringIO()):
            for args in (ARGS, ARGS + ["--live", "--radius", "0"],
                         ARGS + ["--live", "--lat", "nan"],
                         ARGS + ["--live", "--alternative", "shop=books];"]):
                with self.assertRaises(SystemExit):
                    kb.main(args)
            call.assert_not_called()

    def test_duplicate_and_partial_data(self):
        data = json.loads(SAMPLE.read_text())
        data["elements"] *= 2
        args = ("amenity=cafe", [], 24.7136, 46.6753, 500)
        self.assertEqual(len(competitors.discover(data, *args)), 1)
        with self.assertRaises(ValueError):
            competitors.discover(dict(data, remark="timeout"), *args)
        self.assertEqual(competitors.safe_cell(" =1+2"), "' =1+2")
