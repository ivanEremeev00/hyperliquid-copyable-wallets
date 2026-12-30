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


NEW = {
    "copy_cost_bps_day": 8.3,
    "copy_cost_tier": "moderate",
    "days_in_list": 42,
    "streak_days": 7,
    "first_seen_date": "2026-11-27",
}
NO_CAPITAL_TEXT = "No capital: account value is zero, negative or unknown (filter: must be above $0)"


def feed_v261(no_capital=()):
    """The shape of the live v2.6.1 feed. It sends filter_code only for wallets without capital."""
    rows = [wallet(n, turnover_30d=33.3333333333, open_positions=[], **NEW) for n in range(1, 31)]
    filtered = [wallet(n, False, open_positions=[], **NEW) for n in range(171, 181)]
    for row, change in zip(filtered, no_capital, strict=False):
        row.update(change)
    counts = {"total": 40, "swing": 15, "intraday": 15, "scalp": 10, "no_capital": len(no_capital)}
    return {
        "schema_version": 1,
        "updated_at": STAMP,
        "source": "CopyHarbor (https://copy.tgharbor.fyi)",
        "data_ts": STAMP,
        "counts": counts,
        "universe_history_days": 61,
        "wallets": rows,
        "filtered_wallets": filtered,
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
            "fills_per_day,median_hold_min,turnover_ratio,eligible,report_url,"
            "copy_cost_bps_day,copy_cost_tier,days_in_list,streak_days,first_seen_date,filter_code,turnover_30d",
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
            "10 filtered (25.0%): 10 HFT/Scalp/Turnover, 0 no capital.",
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

    def rows(self):
        with (self.root / "data/wallets.csv").open(newline="") as handle:
            return list(csv.DictReader(handle))

    def test_v261_feed(self):
        ud.update(self.root, feed_v261())
        data = json.loads((self.root / "data/wallets.json").read_text())
        self.assertEqual(data["universe_history_days"], 61)
        self.assertEqual(data["counts"], feed_v261()["counts"])
        new = NEW | {"filter_code": None}
        for w in data["wallets"] + data["filtered_wallets"]:
            self.assertEqual({k: w[k] for k in new}, new)
        self.assertEqual(data["wallets"][0]["turnover_30d"], 33.333333)
        self.assertEqual(data["wallets"][0]["turnover_ratio"], 33.33)
        for row in self.rows():
            self.assertEqual({k: row[k] for k in new}, {k: "" if v is None else str(v) for k, v in new.items()})
        text = (self.root / "README.md").read_text()
        self.assertIn("| Median Hold | Copy Cost (bps/d) | Days in List |\n", text)
        self.assertIn("| n/a | 8.3 (moderate) | 42/61 |\n", text)
        self.assertIn("### Copy Cost & 61-Day Track Record", text)
        self.assertIn("`turnover_30d × 7.5 / 30`", text)
        self.assertIn(f"https://copy.tgharbor.fyi/app/?wallets=0x{30:040x}", text)
        self.assertNotIn("no capital: the account value", text)
        self.assertIn("[CC BY 4.0](LICENSE)", text)

    def test_app_link_skips_a_wallet_that_cannot_be_followed(self):
        best, second = (f"0x{n:040x}" for n in (30, 29))
        text = ud.render_readme(ud.normalize(feed_v261(), {best: (False, "portfolio margin")}))
        self.assertIn(f"/app/?wallets={second}", text)
        self.assertNotIn(f"/app/?wallets={best}", text)

    def test_no_capital(self):
        cases = {
            "v2.6.1 null": {"av": None, "filter_code": "no_capital", "filter_reason": NO_CAPITAL_TEXT},
            "v2.6.1 zero": {"av": 0, "filter_code": "no_capital", "filter_reason": NO_CAPITAL_TEXT},
            "v2.6.1 negative": {"av": -5.5, "filter_code": "no_capital", "filter_reason": NO_CAPITAL_TEXT},
            "code only": {"filter_code": "no_capital"},
            "null only": {"av": None},
            "zero only": {"av": 0.0},
            "negative only": {"av": -0.001},
            "reason only": {"filter_reason": NO_CAPITAL_TEXT},
        }
        for name, change in cases.items():
            with self.subTest(name):
                data = ud.normalize(feed_v261([change]))
                reasons = {w["address"]: w["ineligible_reason"] for w in data["filtered_wallets"]}
                address = f"0x{171:040x}"
                self.assertEqual(reasons.pop(address), "filtered: no capital")
                self.assertEqual(set(reasons.values()), {"filtered: too fast to copy"})
                self.assertEqual((data["counts"]["scalp"], data["counts"]["no_capital"]), (10, 1))
                text = ud.render_readme(data)
                self.assertIn("10 filtered (25.0%): 9 HFT/Scalp/Turnover, 1 no capital.", text)
                self.assertIn("1 of the 10 filtered wallets has no capital", text)
                self.assertIn("Apart from the wallets without capital, these make money", text)
                line = next(x for x in text.splitlines() if x.startswith(f"| [`{address}`]"))
                self.assertIn("/) | No capital: account value is zero, negative or unknown", line)

        text = ud.render_readme(ud.normalize(feed_v261([{"av": 0, "filter_reason": NO_CAPITAL_TEXT}] * 10)))
        self.assertIn("10 filtered (25.0%): 0 HFT/Scalp/Turnover, 10 no capital.", text)
        self.assertNotIn("would struggle to get the same trades", text)

    def test_older_feed_without_the_new_fields(self):
        ud.update(self.root, feed())
        data = json.loads((self.root / "data/wallets.json").read_text())
        self.assertIsNone(data["universe_history_days"])
        self.assertEqual(data["counts"]["no_capital"], 0)
        for w in data["wallets"] + data["filtered_wallets"]:
            self.assertEqual([w[k] for k in [*NEW, "filter_code"]], [None] * 6)
            self.assertEqual(w["turnover_30d"], 33.333)
        for row in self.rows():
            self.assertEqual([row[k] for k in [*NEW, "filter_code"]], [""] * 6)
        text = (self.root / "README.md").read_text()
        self.assertIn("### Copy Cost & Track Record", text)
        self.assertIn("| n/a | n/a | n/a |\n", text)
        self.assertNotIn("None", text)

    def test_garbled_new_fields_become_null(self):
        bad = {
            "copy_cost_bps_day": ["8.3", True, -1, float("nan"), float("inf"), 10**400, []],
            "copy_cost_tier": ["LOW", "<b>low</b>", 1, []],
            "days_in_list": ["42", 4.5, True, -1],
            "streak_days": ["7", 1.5, False, -1],
            "first_seen_date": ["2026-02-30", "27.11.2026", "=1+1", "2026-11-27\n", 20261127],
            "filter_code": ["=cmd()", "a|b", "No Capital", "x" * 41, 7, {}],
        }
        for key, values in bad.items():
            for value in values:
                with self.subTest(key=key, value=str(value)[:20]):
                    source = feed_v261()
                    source["filtered_wallets"][0][key] = value
                    rows = ud.normalize(source)["filtered_wallets"]
                    self.assertIsNone(next(w for w in rows if w["address"] == f"0x{171:040x}")[key])
        for value in ("61", True, -1, 6.5):
            self.assertIsNone(ud.normalize(feed_v261() | {"universe_history_days": value})["universe_history_days"])

    def test_cost_and_days_cells(self):
        def cost(value, tier="low", turnover=0.1):
            return ud.cost({"copy_cost_bps_day": value, "copy_cost_tier": tier, "turnover_30d": turnover})

        self.assertEqual(cost(0.0), "<0.1 (low)")  # the feed rounds a small cost to 0
        self.assertEqual(cost(0.0, turnover=0.0), "0.0 (low)")
        self.assertEqual(cost(1234.5, "high"), "1,234.5 (high)")
        self.assertEqual(cost(4.0, None), "4.0")
        self.assertEqual(ud.days({"days_in_list": 0}, 61), "0/61")
        self.assertEqual(ud.days({"days_in_list": 62}, 61), "62")
        self.assertEqual(ud.days({"days_in_list": 5}, None), "5")

    def test_untrusted_text(self):
        evil = "=HYPERLINK(1)\r\n| x | <img src=x onerror=a()> [c](http://e.vil) `d` **e** \\| www.e.vil \u202e\x00"
        source = feed_v261([{"filter_reason": evil}] + [{"filter_reason": f"{c}1+1"} for c in "+-@"])
        ud.update(self.root, source)
        rows = {r["address"]: r for r in self.rows()}
        self.assertEqual(len(rows), 40)
        self.assertTrue(rows[f"0x{171:040x}"]["filter_reason"].startswith("'=HYPERLINK(1) | x |"))
        for n, sign in enumerate("+-@", 172):
            self.assertEqual(rows[f"0x{n:040x}"]["filter_reason"], f"'{sign}1+1")
        text = (self.root / "README.md").read_text()
        self.assertIn(
            "| =HYPERLINK(1) \\| x \\| &lt;img src=x onerror=a()&gt; \\[c\\](http:\\//e.vil) \\`d\\` "
            "\\*\\*e\\*\\* \\\\\\| www\\.e.vil | $",
            text,
        )
        self.assertNotRegex(text, "[\\x00\\r\\u202e]")
        # A negative number is not a formula.
        source["filtered_wallets"][0]["pnl_90d"] = -12.5
        ud.update(self.root, source)
        self.assertIn("-12.5", [r["pnl_90d_usd"] for r in self.rows()])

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
