import contextlib
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import update_dataset as ud

STAMP = 1798412581  # 2026-12-27T23:03:01Z


def wallet(n, copyable=True, **extra):
    row = {
        "addr": f"0x{n:040X}".replace("0X", "0x"),
        "style": ("swing" if n % 2 else "intraday") if copyable else "scalp",
        "copyable": copyable,
        "pnl_30d": n * 1000.129,
        "pnl_90d": n * 2000.0,
        "max_dd": 0.1157,
        "av": 50000.0,
        "fills_day": 12.5,
        "median_hold_min": None,
        "turnover_30d": 33.333,
    }
    if not copyable:
        row["filter_reason"] = "High-frequency / scalper: 267.2 fills/day (filter: 100 or more), a | b"
    return row | extra


def feed(copyable=30, filtered=10):
    return {
        "updated_at": STAMP,
        "wallets": [wallet(n) for n in range(1, copyable + 1)],
        "filtered_wallets": [wallet(n, False) for n in range(171, 171 + filtered)],
    }


class DatasetTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def files(self):
        return {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

    def run_main(self, raw):
        with tempfile.NamedTemporaryFile() as source, contextlib.redirect_stderr(io.StringIO()):
            Path(source.name).write_bytes(raw)
            with contextlib.redirect_stdout(io.StringIO()):
                return ud.main(["--input-file", source.name, "--root", str(self.root)])

    def test_csv_schema_and_order(self):
        ud.update(self.root, feed())
        with (self.root / "data/wallets.csv").open(newline="") as handle:
            reader = csv.DictReader(handle)
            rows = list(reader)
        self.assertEqual(
            ",".join(reader.fieldnames),
            "address,copyable,style,filter_reason,pnl_30d_usd,pnl_90d_usd,max_dd_pct,account_value_usd,"
            "fills_per_day,median_hold_min,turnover_ratio,eligible,report_url",
        )
        self.assertEqual([r["copyable"] for r in rows], ["true"] * 30 + ["false"] * 10)
        for group in (rows[:30], rows[30:]):
            pnl = [float(r["pnl_30d_usd"]) for r in group]
            self.assertEqual(pnl, sorted(pnl, reverse=True))
        self.assertEqual(rows[0]["pnl_30d_usd"], "30003.87")
        self.assertEqual(rows[0]["max_dd_pct"], "11.57")
        self.assertEqual(rows[0]["median_hold_min"], "")
        for row in rows:
            self.assertEqual(row["address"], row["address"].lower())
            self.assertEqual(row["report_url"], f"https://copy.tgharbor.fyi/wallets/{row['address']}/")

    def test_json_structure_and_daily_history(self):
        ud.update(self.root, feed())
        raw = (self.root / "data/wallets.json").read_text()
        data = json.loads(raw)
        self.assertEqual(data["source"], ud.FEED_URL)
        self.assertEqual(data["license"], "CC-BY-4.0")
        self.assertEqual(data["attribution"], "CopyHarbor (https://copy.tgharbor.fyi)")
        self.assertEqual(data["updated_at"], "2026-12-27T23:03:01Z")
        self.assertEqual(
            data["summary"],
            {"tracked": 40, "copyable": 30, "swing": 15, "intraday": 15, "filtered": 10, "filtered_share_pct": 25.0},
        )
        self.assertEqual((len(data["wallets"]), len(data["filtered_wallets"])), (30, 10))
        self.assertEqual((self.root / "data/history/2026-12-27.json").read_text(), raw)

        ud.update(self.root, feed() | {"updated_at": STAMP + 86400})
        self.assertEqual(
            sorted(p.name for p in (self.root / "data/history").iterdir()), ["2026-12-27.json", "2026-12-28.json"]
        )
        self.assertEqual((self.root / "data/history/2026-12-27.json").read_text(), raw)

    def test_readme_links_and_stats(self):
        ud.update(self.root, feed())
        text = (self.root / "README.md").read_text()
        self.assertTrue(text.startswith(f"# Hyperliquid Copyable Wallets Dataset (CopyHarbor)\n\n{ud.CANONICAL}\n"))
        self.assertIn(
            "Snapshot date: 2026-12-27 — 40 tracked wallets: 30 copyable (15 Swing, 15 Intraday), "
            "10 filtered HFT/Scalp/Turnover (25.0%).",
            text,
        )
        for n in [*range(6, 31), *range(171, 181)]:
            address = f"0x{n:040x}"
            self.assertIn(f"[`{address}`](https://copy.tgharbor.fyi/wallets/{address}/)", text)
        self.assertNotIn(f"{5:040x}", text)  # rank 26
        self.assertIn("a \\| b", text)
        self.assertIn(ud.REPORT_URL, text)
        self.assertNotIn(ud.REPORT_URL, ud.render_readme(ud.normalize(feed()), report_live=False))

    def test_eligibility(self):
        best, second, third = (f"0x{n:040x}" for n in (30, 29, 28))
        leaders = ud.parse_leaders(
            {
                "leaders": [
                    {"address": best, "eligible": False, "reason": "portfolio margin"},
                    {"address": second, "eligible": True, "reason": None},
                    {"address": third, "eligible": False, "reason": "not checked yet"},
                ]
            }
        )
        data = ud.normalize(feed(), leaders)
        self.assertEqual([w["eligible"] for w in data["wallets"][:4]], [False, True, None, None])
        self.assertEqual(data["wallets"][0]["ineligible_reason"], "portfolio margin")
        self.assertTrue(all(w["eligible"] is False for w in data["filtered_wallets"]))
        text = ud.render_readme(data)
        self.assertIn(f"wallets/{best}/) †", text)
        self.assertNotIn(f"wallets/{second}/) †", text)
        self.assertNotIn("†", ud.render_readme(ud.normalize(feed())))

    def test_same_input_changes_nothing(self):
        self.assertEqual(len(ud.update(self.root, feed())), 4)
        before = self.files()
        shuffled = feed()
        shuffled["wallets"].reverse()
        self.assertEqual(ud.update(self.root, feed()), [])
        self.assertEqual(ud.update(self.root, shuffled), [])
        self.assertEqual(self.files(), before)

    def test_bad_feed_changes_nothing(self):
        self.assertEqual(self.run_main(json.dumps(feed()).encode()), 0)
        before = self.files()
        good = feed()
        bad = {
            "empty file": b"",
            "html": b"<html>502</html>",
            "not an object": b"[]",
            "no lists": b"{}",
            "too few wallets": json.dumps(feed(6, 3)).encode(),
            "no filtered list": json.dumps({k: v for k, v in good.items() if k != "filtered_wallets"}).encode(),
            "no time": json.dumps(good | {"updated_at": None}).encode(),
            "repeated wallet": json.dumps(good | {"wallets": good["wallets"] + good["wallets"][:1]}).encode(),
            "bad address": json.dumps(good | {"wallets": [*good["wallets"], wallet(40, addr="0x12")]}).encode(),
            "nan": json.dumps(good | {"wallets": [*good["wallets"], wallet(40, pnl_30d=float("nan"))]}).encode(),
            "wrong list": json.dumps(good | {"wallets": [*good["wallets"], wallet(40, False)]}).encode(),
        }
        for name, raw in bad.items():
            with self.subTest(name):
                self.assertEqual(self.run_main(raw), 1)
                self.assertEqual(self.files(), before)
        self.assertEqual(self.run_main(json.dumps(feed(7, 3)).encode()), 0)  # exactly 10 is enough

    def test_http_failure_changes_nothing(self):
        error = ud.urllib.error.HTTPError(ud.FEED_URL, 503, "down", None, None)
        with (
            mock.patch.object(ud.urllib.request, "urlopen", side_effect=error) as urlopen,
            mock.patch.object(ud.time, "sleep"),
            contextlib.redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(ud.main(["--root", str(self.root)]), 1)
        self.assertEqual(self.files(), {})
        self.assertEqual(urlopen.call_args.args[0].get_header("User-agent"), "CopyHarbor-Dataset/1.0")


if __name__ == "__main__":
    unittest.main()
