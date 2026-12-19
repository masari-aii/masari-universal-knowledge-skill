import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

import kb


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.notes = kb.load("example-library.json")["notes"]

    def run_command(self, *args):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(kb.main(["kb.py", *map(str, args)]), 0)
        return output.getvalue()

    def test_search(self):
        for word in ("security", "الحِمَايَة"):
            self.assertIn("حماية البيانات", self.run_command("search", "example-library.md", word))

    def test_labels(self):
        self.notes[0].update(client="مساري", project="تطبيق")
        data = {"schema": kb.SCHEMA, "notes": self.notes}
        out = self.root / "library.md"
        kb.cmd_convert(data, str(out))
        self.assertIn("صوتية", self.run_command("search", out, "voice", "--client", "مساري", "--project", "تطبيق"))
        self.assertEqual("", self.run_command("search", out, "voice", "--client", "آخر"))

    def test_audit(self):
        a = dict(self.notes[0], body="السعر: 10")
        b = dict(a, id="20260101-02", slug="second")
        self.assertEqual(next(kb.inspect_pairs([a,b]))[0], "duplicate")
        b["body"] = "السعر: 15"
        self.assertEqual(next(kb.inspect_pairs([a,b]))[0], "possible-conflict")
        for field in ("client", "project", "sensitivity"):
            self.assertFalse(list(kb.inspect_pairs([a, dict(b, **{field:"other"})])))

    def test_autolink(self):
        a = self.notes[0]
        b = dict(a, id="20260101-02", slug="second", body="تسجيل على الهاتف")
        source, first, second = [self.root / name for name in ("source.json","a.json","b.json")]
        source.write_text(json.dumps({"schema":kb.SCHEMA, "notes":[a,b]}))
        self.run_command("autolink", source, first)
        self.run_command("autolink", first, second)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        self.assertEqual(kb.cmd_links(kb.load(str(first))), ([], []))
        self.assertEqual(kb.load(str(source))["notes"][0]["links"], [])

    def test_regions(self):
        names = self.run_command("regions").splitlines()
        self.assertEqual(len(set(names)), 13)
        table = self.run_command("feasibility", "--all")
        self.assertEqual(table, Path("skills/feasibility-study/saudi.md").read_text())
        for name in names:
            self.assertIn("| " + name + " |", table)
        selected = self.run_command("feasibility", "--region", "الشرقية", "--city", "الدمام")
        self.assertIn("| المنطقة الشرقية |  | الدمام |", selected)
        pair = self.run_command("feasibility", "--region", "منطقة الرياض", "--region", "عسير")
        self.assertEqual(pair.count("\n|"), 4)
        for args in [("--region","جدة"), ("--all","--city","جدة")]:
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                self.run_command("feasibility", *args)

    def test_documents(self):
        try:
            import docx
            import weasyprint
        except ImportError:
            self.skipTest("Install requirements-export.txt")
        for ext in ("pdf", "docx"):
            out = self.root / ("sample." + ext)
            self.run_command("export", "example-library.json", out)
            if ext == "pdf":
                self.assertTrue(out.read_bytes().startswith(b"%PDF"))
            else:
                with zipfile.ZipFile(out) as z:
                    self.assertIn("ملاحظات صوتية", z.read("word/document.xml").decode())
