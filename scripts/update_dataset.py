#!/usr/bin/env python3
"""Rebuild the dataset and README from CopyHarbor's public feed. Standard library only.

Everything is validated and rendered in memory first. If any step fails, no file is touched and the exit code is 1.
The output depends only on the inputs, so running it twice on the same feed changes nothing.
"""

import argparse
import csv
import io
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import UTC, date, datetime
from pathlib import Path

SITE = "https://copy.tgharbor.fyi"
FEED_URL = f"{SITE}/feed/wallets.json"
LEADERS_URL = f"{SITE}/api/leaders"
REPORT_URL = f"{SITE}/reports/hyperliquid-copyability-2026-12/"
REPO_URL = "https://github.com/ivanEremeev00/hyperliquid-copyable-wallets"
RAW_URL = "https://raw.githubusercontent.com/ivanEremeev00/hyperliquid-copyable-wallets/main"
ENGINE_URL = "https://github.com/ivanEremeev00/hypertape"
USER_AGENT = "CopyHarbor-Dataset/1.0"
ATTRIBUTION = f"CopyHarbor ({SITE})"
CANONICAL = (
    "CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard "
    "of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied "
    "fill."
)
MIN_WALLETS = 10
TOP_N = 25
ADDRESS = re.compile(r"0x[0-9a-f]{40}")
CODE = re.compile(r"[a-z0-9_]{1,40}")
STYLES = {True: {"swing", "intraday"}, False: {"scalp"}}
COLUMNS = [
    "address",
    "copyable",
    "style",
    "filter_reason",
    "pnl_30d_usd",
    "pnl_90d_usd",
    "max_dd_pct",
    "account_value_usd",
    "fills_per_day",
    "median_hold_min",
    "turnover_ratio",
    "eligible",
    "report_url",
    # New columns go last, so that code which reads the older ones by position keeps working.
    "copy_cost_bps_day",
    "copy_cost_tier",
    "days_in_list",
    "streak_days",
    "first_seen_date",
    "filter_code",
    "turnover_30d",
]
NO_CAPITAL = "no_capital"
NO_CAPITAL_REASON = "filtered: no capital"


class FeedError(Exception):
    """The input cannot be trusted, so the published files must stay as they are."""


# --- input ---------------------------------------------------------------------------------------------------------


def fetch(url: str, attempts: int = 3) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                if response.status != 200:
                    raise FeedError(f"{url} answered HTTP {response.status}")
                return response.read()
        except (urllib.error.URLError, OSError) as error:
            if attempt == attempts:
                raise FeedError(f"{url} failed: {error}") from error
            time.sleep(2 * attempt)
    raise AssertionError("unreachable")


def page_exists(url: str) -> bool:
    try:
        fetch(url, attempts=1)
        return True
    except FeedError:
        return False


def parse(raw: bytes) -> dict:
    try:
        data = json.loads(raw)
    except ValueError as error:
        raise FeedError(f"invalid JSON: {error}") from error
    if not isinstance(data, dict):
        raise FeedError("the top level of the JSON is not an object")
    return data


def number(row: dict, key: str, digits: int, scale: float = 1, required: bool = False) -> float | None:
    value = row.get(key)
    if value is None and not required:
        return None
    if isinstance(value, bool) or not isinstance(value, int | float) or not math.isfinite(value):
        raise FeedError(f"{row.get('addr')}: {key} is not a number: {value!r}")
    return round(value * scale, digits) + 0.0  # + 0.0 turns -0.0 into 0.0


def text(value: object) -> str | None:
    """One line without control or invisible characters, or None if nothing is left."""
    if not isinstance(value, str):
        return None
    return " ".join("".join(c if c.isprintable() else " " for c in value).split())[:300] or None


# The fields below are optional. An older feed lacks them, and a garbled one becomes null.


def optional_number(value: object, digits: int) -> float | None:
    if isinstance(value, bool) or not isinstance(value, int | float) or not 0 <= value < 1e12:
        return None
    return round(float(value), digits) + 0.0


def count(value: object) -> int | None:
    return value if type(value) is int and 0 <= value <= 1_000_000 else None


def iso_date(value: object) -> str | None:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value).isoformat()
    except ValueError:
        return None


def has_no_capital(row: dict) -> bool:
    """Whether a filtered wallet has nothing to size a copy against. It can be too fast as well."""
    return (
        row.get("filter_code") == NO_CAPITAL
        or row.get("av") is None
        or row["av"] <= 0
        or (text(row.get("filter_reason")) or "").lower().startswith("no capital")
    )


def parse_leaders(data: dict) -> dict[str, tuple[bool | None, str | None]]:
    """Address -> (can the hosted app follow it, why not). Accounts it has not checked lately stay unknown."""
    leaders = {}
    for row in data.get("leaders") or []:
        address, eligible, reason = str(row.get("address")).lower(), row.get("eligible"), row.get("reason")
        if str(reason).startswith("not checked"):
            eligible = None
        if isinstance(eligible, bool):
            leaders[address] = (eligible, None if eligible else text(reason))
    return leaders


def normalize(feed: dict, leaders: dict | None = None) -> dict:
    """Validate the feed and return the content of data/wallets.json."""
    leaders = leaders or {}
    groups = {True: feed.get("wallets"), False: feed.get("filtered_wallets")}
    if not all(isinstance(rows, list) for rows in groups.values()):
        raise FeedError("wallets or filtered_wallets is missing")
    total = sum(map(len, groups.values()))
    if total < MIN_WALLETS:
        raise FeedError(f"only {total} wallets, expected at least {MIN_WALLETS}")
    stamp = feed.get("updated_at")
    if isinstance(stamp, bool) or not isinstance(stamp, int | float) or not 1.6e9 < stamp < 4e9:
        raise FeedError(f"updated_at is not a Unix time in seconds: {stamp!r}")

    seen: set[str] = set()
    result: dict[bool, list[dict]] = {}
    for copyable, rows in groups.items():
        out = []
        for row in rows:
            if not isinstance(row, dict):
                raise FeedError("a wallet is not an object")
            address = str(row.get("addr")).lower()
            if not ADDRESS.fullmatch(address) or address in seen:
                raise FeedError(f"bad or repeated address: {address}")
            seen.add(address)
            style, reason = row.get("style"), text(row.get("filter_reason"))
            if style not in STYLES[copyable] or row.get("copyable", copyable) is not copyable:
                raise FeedError(f"{address}: style {style!r} does not belong in this list")
            if not copyable and not reason:
                raise FeedError(f"{address}: filtered without a reason")
            account_value = number(row, "av", 2)
            if copyable:
                eligible, why_not = leaders.get(address, (None, None))
            else:
                eligible = False
                why_not = NO_CAPITAL_REASON if has_no_capital(row) else "filtered: too fast to copy"
            tier, code = row.get("copy_cost_tier"), row.get("filter_code")
            out.append(
                {
                    "address": address,
                    "copyable": copyable,
                    "style": style,
                    "filter_reason": None if copyable else reason,
                    "pnl_30d_usd": number(row, "pnl_30d", 2, required=True),
                    "pnl_90d_usd": number(row, "pnl_90d", 2),
                    "max_dd_pct": number(row, "max_dd", 2, scale=100),
                    "account_value_usd": account_value,
                    "fills_per_day": number(row, "fills_day", 1),
                    "median_hold_min": number(row, "median_hold_min", 1),
                    "turnover_ratio": number(row, "turnover_30d", 2),
                    "eligible": eligible,
                    "ineligible_reason": why_not,
                    "report_url": f"{SITE}/wallets/{address}/",
                    "copy_cost_bps_day": optional_number(row.get("copy_cost_bps_day"), 2),
                    "copy_cost_tier": tier if tier in ("low", "moderate", "high") else None,
                    "days_in_list": count(row.get("days_in_list")),
                    "streak_days": count(row.get("streak_days")),
                    "first_seen_date": iso_date(row.get("first_seen_date")),
                    "filter_code": code if isinstance(code, str) and CODE.fullmatch(code) else None,
                    "turnover_30d": number(row, "turnover_30d", 6),
                }
            )
        result[copyable] = sorted(out, key=lambda w: (-w["pnl_30d_usd"], w["address"]))

    kept, filtered = result[True], result[False]
    swing, intraday = (sum(w["style"] == style for w in kept) for style in ("swing", "intraday"))
    return {
        "source": FEED_URL,
        "license": "CC-BY-4.0",
        "attribution": ATTRIBUTION,
        "updated_at": datetime.fromtimestamp(stamp, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "summary": {
            "tracked": total,
            "copyable": len(kept),
            "swing": swing,
            "intraday": intraday,
            "filtered": len(filtered),
            "filtered_share_pct": round(100 * len(filtered) / total, 1),
        },
        "universe_history_days": count(feed.get("universe_history_days")),
        # The names of the feed, counted here so that they always match the rows. no_capital is a part of scalp.
        "counts": {
            "total": total,
            "swing": swing,
            "intraday": intraday,
            "scalp": len(filtered),
            "no_capital": sum(w["ineligible_reason"] == NO_CAPITAL_REASON for w in filtered),
        },
        "wallets": kept,
        "filtered_wallets": filtered,
    }


# --- output --------------------------------------------------------------------------------------------------------


def render_csv(data: dict) -> str:
    def cell(value: object) -> object:
        if value is None or isinstance(value, bool):
            return {None: "", True: "true", False: "false"}[value]
        # A spreadsheet runs text that starts like this as a formula. Numbers, negative ones too, stay as they are.
        return f"'{value}" if isinstance(value, str) and value.startswith(("=", "+", "-", "@")) else value

    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(COLUMNS)
    for wallet in data["wallets"] + data["filtered_wallets"]:
        writer.writerow([cell(wallet[column]) for column in COLUMNS])
    return out.getvalue()


def usd(value: float | None) -> str:
    if value is None:
        return "n/a"
    return f"{'-' if value < 0 else ''}${abs(value):,.0f}"


def plain(value: float | None, suffix: str = "") -> str:
    return "n/a" if value is None else f"{value:,.1f}{suffix}"


def hold(minutes: float | None) -> str:
    if minutes is None:
        return "n/a"
    return f"{minutes / 60:,.1f} h" if minutes >= 60 else f"{minutes:g} min"


def cost(wallet: dict) -> str:
    value, tier = wallet["copy_cost_bps_day"], wallet["copy_cost_tier"]
    if value is None:
        return "n/a"
    # The feed rounds to one decimal, so 0 for a wallet that trades is small and not free.
    shown = "<0.1" if value < 0.05 and (value or wallet["turnover_30d"]) else f"{value:,.1f}"
    return f"{shown} ({tier})" if tier else shown


def days(wallet: dict, history: int | None) -> str:
    value = wallet["days_in_list"]
    if value is None:
        return "n/a"
    return f"{value}/{history}" if history and history >= value else str(value)


def markdown(value: str) -> str:
    """Show text from the feed as plain text: no HTML, links, images, formatting or extra table cells."""
    value = value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    value = re.sub(r"([\\`*_~|\[\]$])", r"\\\1", value)
    # GitHub also links bare addresses.
    return re.sub(r"(?i)\bwww\.", lambda m: m[0][:-1] + "\\.", value.replace("://", ":\\//"))


def reason(wallet: dict) -> str:
    """An older feed can name only the speed of a wallet that has no capital either."""
    why = wallet["filter_reason"]
    if wallet["ineligible_reason"] != NO_CAPITAL_REASON or why.lower().startswith("no capital"):
        return why
    return f"No capital: account value is zero, negative or unknown. Also: {why}"


def link(wallet: dict) -> str:
    return f"[`{wallet['address']}`]({wallet['report_url']})"


def table(head: list[str], rows: list[list[str]]) -> str:
    align = ["---" if name in {"Address", "Style", "Reason"} else "---:" for name in head]
    return "\n".join(f"| {' | '.join(cells)} |" for cells in [head, align, *rows])


def render_readme(data: dict, report_live: bool = True) -> str:
    s, day = data["summary"], data["updated_at"][:10]
    top = data["wallets"][:TOP_N]
    history, no_capital = data["universe_history_days"], data["counts"]["no_capital"]
    top_rows = [
        [
            str(rank),
            link(w) + (" †" if w["eligible"] is False else ""),
            w["style"].capitalize(),
            usd(w["pnl_30d_usd"]),
            plain(w["max_dd_pct"], "%"),
            plain(w["fills_per_day"]),
            hold(w["median_hold_min"]),
            cost(w),
            days(w, history),
        ]
        for rank, w in enumerate(top, 1)
    ]
    filtered_rows = [
        [
            link(w),
            markdown(reason(w)),
            usd(w["pnl_30d_usd"]),
            plain(w["fills_per_day"]),
            hold(w["median_hold_min"]),
            plain(w["turnover_ratio"], "x"),
        ]
        for w in data["filtered_wallets"]
    ]
    unmeasured = sum(w["median_hold_min"] is None for w in data["wallets"])
    dagger = (
        "\n† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. "
        "`ineligible_reason` in `data/wallets.json` says why.\n"
        if any(w["eligible"] is False for w in top)
        else ""
    )
    too_fast = (
        "These wallets make money, but a follower would struggle to get the same trades at similar prices."
        if no_capital < s["filtered"]
        else ""
    )
    empty = (
        f"{no_capital} of the {s['filtered']} filtered wallets {'has' if no_capital == 1 else 'have'} no capital: "
        "the account value is zero, negative or unknown, so there is nothing to size a copy against. "
        'Their reason below starts with "No capital".'
        if no_capital
        else ""
    )
    if too_fast and empty:
        too_fast = too_fast.replace("These wallets", "Apart from the wallets without capital, these")
    filtered_note = "\n\n".join(filter(None, [too_fast, empty]))
    example = next((w["address"] for w in top if w["eligible"] is not False), None)
    app = (
        f" To set up a copy, open `{SITE}/app/?wallets=<address>`, for example "
        f"[with one wallet from this table]({SITE}/app/?wallets={example})."
        if example
        else ""
    )
    window = f"the {history} daily lists" if history else "the daily lists"
    report = f"- [Hyperliquid copyability report, December 2026]({REPORT_URL})\n" if report_live else ""
    return f"""# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

{CANONICAL}

This repository is a daily snapshot of the wallets behind that leaderboard: the ones that trade slowly enough to be copied, and the ones filtered out because they trade too fast, turn over too much or have no capital.

**Snapshot date: {day} — {s["tracked"]} tracked wallets: {s["copyable"]} copyable ({s["swing"]} Swing, {s["intraday"]} Intraday), {s["filtered"]} filtered ({s["filtered_share_pct"]}%): {s["filtered"] - no_capital} HFT/Scalp/Turnover, {no_capital} no capital.**

## Download

- [`data/wallets.csv`](data/wallets.csv): every tracked wallet, one row each ([raw]({RAW_URL}/data/wallets.csv))
- [`data/wallets.json`](data/wallets.json): the same wallets with summary counts ([raw]({RAW_URL}/data/wallets.json))
- [`data/history/`](data/history/): one JSON snapshot per UTC day

```python
import pandas as pd

df = pd.read_csv("{RAW_URL}/data/wallets.csv")
swing = df[df["copyable"] & (df["style"] == "swing")]
print(swing[["address", "pnl_30d_usd", "max_dd_pct", "fills_per_day"]].head(10))
```

## Top {len(top)} Copyable Wallets

Sorted by 30-day PnL. Each address links to its report.

{table(["Rank", "Address", "Style", "30d PnL", "Max DD", "Fills/day", "Median Hold", "Copy Cost (bps/d)", "Days in List"], top_rows)}
{dagger}
### Copy Cost & {f"{history}-Day " if history else ""}Track Record

- **Copy cost** is the estimated fee for mirroring every trade in proportion, in basis points of equity per day: `turnover_30d × 7.5 / 30`. The 7.5 bps are the 4.5 bps Hyperliquid taker fee plus the 3 bps builder fee. Low is ≤ 5, moderate ≤ 15 and high > 15. Slippage and funding come on top.
- **Days in list** counts on how many of {window} kept by CopyHarbor the wallet was tracked, as copyable or as filtered. It says how long the wallet has been observed, not how well it traded.

Each address links to the wallet report with these figures.{app}

## Filtered Uncopyable / HFT Wallets

{filtered_note}

{table(["Address", "Reason", "30d PnL", "Fills/day", "Median Hold", "Turnover"], filtered_rows)}

## Methodology

A wallet is copyable when it passes all four rules:

| Rule | Passes | Why it matters |
| --- | --- | --- |
| Pace | <100 fills/day | A follower cannot keep up with hundreds of fills, and each one costs fees |
| Holding time | >=30 min median hold | On a shorter trade, the delay in copying takes a large share of the move |
| Turnover | <=120x 30-day volume / account value | Fees grow with volume and can eat the whole edge |
| Capital | Account value above $0 | A copy is sized in proportion to the account value |

Copyable wallets are then split by style. **Swing** means at most 30 fills a day, a median hold of at least 60 minutes, turnover up to 50x and drawdown up to 25%. The rest are **Intraday**.

Read the numbers with these limits in mind:

- **Fills and holding time come from a two-day sample.** `0.0` fills per day means no fills in that window. A median hold needs a position that was both opened and closed inside it, so it is often missing.
- **A missing value does not fail a rule, except for the account value.** {unmeasured} of the {s["copyable"]} copyable wallets here have no measured median hold. They passed on the other rules only.
- **This is not a random sample.** Wallets are tracked because they were already profitable, so the list says nothing about how the average Hyperliquid trader does.
- **The list changes.** Wallets join and leave it. For a backtest, use the snapshot from the date you start at, not today's list.

### Columns

| Column | Meaning |
| --- | --- |
| `address` | Wallet address, lower case |
| `copyable` | `true` if no rule above was broken |
| `style` | `swing`, `intraday` or `scalp`. The feed uses `scalp` for every filtered wallet, also for one without capital |
| `filter_reason` | The broken rules with this wallet's figures. Empty for copyable wallets |
| `pnl_30d_usd`, `pnl_90d_usd` | Perpetuals PnL over 30 and 90 days |
| `max_dd_pct` | Largest 90-day drawdown of PnL, as a percentage of peak account value |
| `account_value_usd` | Account value |
| `fills_per_day` | Average fills per day in the sample |
| `median_hold_min` | Median holding time in minutes. Empty if not measured |
| `turnover_ratio` | 30-day volume divided by account value |
| `eligible` | Whether CopyHarbor can follow the account now. `false` for filtered wallets, portfolio margin and accounts with too little equity. Empty if unknown |
| `report_url` | Wallet report on CopyHarbor |
| `copy_cost_bps_day` | Estimated fees for mirroring every trade, in basis points of equity per day |
| `copy_cost_tier` | `low` (≤ 5), `moderate` (≤ 15) or `high` (> 15) |
| `days_in_list` | Number of daily CopyHarbor lists with this wallet, out of `universe_history_days` in `data/wallets.json` |
| `streak_days` | Number of lists in a row with this wallet, up to the newest one. 0 if it is not in the newest |
| `first_seen_date` | First daily list with this wallet. On the first day of the records it means "on or before" |
| `filter_code` | Code from the feed, such as `no_capital`. Usually empty: the feed sets it only when speed or turnover is not the main reason |
| `turnover_30d` | Same as `turnover_ratio`, with more decimals |

The new columns are empty when the feed does not have the value. In `data/wallets.json`, `counts.no_capital` is the number of filtered wallets without capital, and `ineligible_reason` says `{NO_CAPITAL_REASON}` for them.

## License and attribution

The dataset is free to use, commercial use included, under [CC BY 4.0](LICENSE). Credit it as `CopyHarbor (https://copy.tgharbor.fyi)`, with a link where the format allows one.

## Links

- [All wallet reports]({SITE}/wallets/)
{report}- [Wallet scanner]({SITE}/scanner/): check any address, tracked or not. It reads the latest 200 fills and uses its own rules, so its verdict can differ from this list
- [ivanEremeev00/hypertape]({ENGINE_URL}): the open-source copy-trading engine and MCP server
- [Request a wallet check](https://github.com/ivanEremeev00/hypertape/discussions/2)

The files are rebuilt every day by [`scripts/update_dataset.py`](scripts/update_dataset.py) from the [public feed]({FEED_URL}).

CopyHarbor is not affiliated with Hyperliquid. Past results do not predict returns, copy trading can lose money, and nothing here is financial advice.
"""


def write_all(root: Path, files: dict[str, str]) -> list[str]:
    """Write only what differs. Every temporary file is complete before the first one replaces anything."""
    changed = [
        name
        for name, text in files.items()
        if not (root / name).exists() or (root / name).read_bytes() != text.encode()
    ]
    for name in changed:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.with_name(path.name + ".tmp").write_bytes(files[name].encode())
    for name in changed:
        path = root / name
        os.replace(path.with_name(path.name + ".tmp"), path)
    return changed


def update(root: Path, feed: dict, leaders: dict | None = None, report_live: bool = True) -> list[str]:
    data = normalize(feed, leaders)
    text = json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    return write_all(
        root,
        {
            "data/wallets.csv": render_csv(data),
            "data/wallets.json": text,
            f"data/history/{data['updated_at'][:10]}.json": text,
            "README.md": render_readme(data, report_live),
        },
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--input-file", type=Path, help="read the feed from a file and make no network requests")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="repository to update")
    args = parser.parse_args(argv)
    leaders, report_live = {}, True
    try:
        if args.input_file:
            feed = parse(args.input_file.read_bytes())
        else:
            feed = parse(fetch(FEED_URL))
            report_live = page_exists(REPORT_URL)
            try:
                leaders = parse_leaders(parse(fetch(LEADERS_URL)))
            except (FeedError, AttributeError, TypeError) as error:  # optional: the column is left empty
                print(f"warning: eligibility unknown: {error}", file=sys.stderr)
        changed = update(args.root, feed, leaders, report_live)
    except (FeedError, OSError) as error:
        print(f"error: {error}. No dataset file was changed.", file=sys.stderr)
        return 1
    print(f"updated: {', '.join(changed)}" if changed else "no changes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
