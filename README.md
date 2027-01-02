# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied fill.

This repository is a daily snapshot of the wallets behind that leaderboard: the ones that trade slowly enough to be copied, and the ones filtered out because they trade too fast, turn over too much or have no capital.

**Snapshot date: 2027-01-02 — 56 tracked wallets: 30 copyable (13 Swing, 17 Intraday), 26 filtered (46.4%): 26 HFT/Scalp/Turnover, 0 no capital.**

## Download

- [`data/wallets.csv`](data/wallets.csv): every tracked wallet, one row each ([raw](https://raw.githubusercontent.com/ivanEremeev00/hyperliquid-copyable-wallets/main/data/wallets.csv))
- [`data/wallets.json`](data/wallets.json): the same wallets with summary counts ([raw](https://raw.githubusercontent.com/ivanEremeev00/hyperliquid-copyable-wallets/main/data/wallets.json))
- [`data/history/`](data/history/): one JSON snapshot per UTC day

```python
import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/ivanEremeev00/hyperliquid-copyable-wallets/main/data/wallets.csv")
swing = df[df["copyable"] & (df["style"] == "swing")]
print(swing[["address", "pnl_30d_usd", "max_dd_pct", "fills_per_day"]].head(10))
```

## Top 25 Copyable Wallets

Sorted by 30-day PnL. Each address links to its report.

| Rank | Address | Style | 30d PnL | Max DD | Fills/day | Median Hold | Copy Cost (bps/d) | Days in List |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | [`0xda3768e9299e1fd81708ec030dac5ea37125f7b5`](https://copy.tgharbor.fyi/wallets/0xda3768e9299e1fd81708ec030dac5ea37125f7b5/) † | Intraday | $3,511,401 | 32.2% | 75.3 | 6.0 h | 2.6 (low) | 8/65 |
| 2 | [`0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315`](https://copy.tgharbor.fyi/wallets/0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315/) | Intraday | $568,746 | 13.0% | 92.4 | 33.1 h | 2.5 (low) | 6/65 |
| 3 | [`0x416bf0c000935bfeb47348ed0e697098c9376730`](https://copy.tgharbor.fyi/wallets/0x416bf0c000935bfeb47348ed0e697098c9376730/) † | Intraday | $472,812 | 22.8% | 0.0 | n/a | 29.6 (high) | 2/65 |
| 4 | [`0x28595150c2e47d8291d994883fac8fe501efd3d8`](https://copy.tgharbor.fyi/wallets/0x28595150c2e47d8291d994883fac8fe501efd3d8/) | Intraday | $418,844 | 34.9% | 6.8 | n/a | 0.7 (low) | 22/65 |
| 5 | [`0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548`](https://copy.tgharbor.fyi/wallets/0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548/) | Swing | $276,070 | 23.9% | 0.0 | n/a | 3.5 (low) | 9/65 |
| 6 | [`0x591dc00caa73658b99cbd5398484cf5e833dc3d5`](https://copy.tgharbor.fyi/wallets/0x591dc00caa73658b99cbd5398484cf5e833dc3d5/) | Intraday | $200,902 | 22.1% | 48.8 | n/a | 4.1 (low) | 22/65 |
| 7 | [`0x188f2447f7517f46a6c617aecf950b740cd8eb98`](https://copy.tgharbor.fyi/wallets/0x188f2447f7517f46a6c617aecf950b740cd8eb98/) | Intraday | $148,220 | 34.0% | 84.9 | n/a | 5.0 (low) | 2/65 |
| 8 | [`0xb7124430f4d51d93f038ac793faa46767403bc5c`](https://copy.tgharbor.fyi/wallets/0xb7124430f4d51d93f038ac793faa46767403bc5c/) | Swing | $119,925 | 11.2% | 0.0 | n/a | 4.3 (low) | 15/65 |
| 9 | [`0x1eade926f85b910cc558c6f014ca65bf7f0f9f72`](https://copy.tgharbor.fyi/wallets/0x1eade926f85b910cc558c6f014ca65bf7f0f9f72/) | Intraday | $105,762 | 31.3% | 8.5 | n/a | 3.8 (low) | 11/65 |
| 10 | [`0x4494157045051687b7078a18206b43ca399dd040`](https://copy.tgharbor.fyi/wallets/0x4494157045051687b7078a18206b43ca399dd040/) | Intraday | $74,834 | 34.2% | 8.4 | n/a | 3.6 (low) | 26/65 |
| 11 | [`0x025c62433ecf89ed45edf7f41bf05318204d0b2b`](https://copy.tgharbor.fyi/wallets/0x025c62433ecf89ed45edf7f41bf05318204d0b2b/) † | Swing | $55,498 | 22.3% | 1.0 | n/a | 1.9 (low) | 5/65 |
| 12 | [`0x3e72d5fd634a27aa8fbaf766efc064c414015ddb`](https://copy.tgharbor.fyi/wallets/0x3e72d5fd634a27aa8fbaf766efc064c414015ddb/) | Intraday | $35,149 | 24.3% | 70.9 | n/a | 1.7 (low) | 1/65 |
| 13 | [`0x403d3b21ba8bef93b93460d7ac778c4cce52bc16`](https://copy.tgharbor.fyi/wallets/0x403d3b21ba8bef93b93460d7ac778c4cce52bc16/) | Swing | $34,000 | 23.6% | 27.8 | n/a | 6.8 (moderate) | 10/65 |
| 14 | [`0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed`](https://copy.tgharbor.fyi/wallets/0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed/) | Intraday | $32,540 | 31.9% | 24.3 | 2.6 h | 5.8 (moderate) | 16/65 |
| 15 | [`0x9cfd5c45334201f50156a923c93a4a64a857b19b`](https://copy.tgharbor.fyi/wallets/0x9cfd5c45334201f50156a923c93a4a64a857b19b/) | Swing | $31,212 | 16.8% | 0.0 | n/a | 1.6 (low) | 16/65 |
| 16 | [`0x2409b56bc79c86c494152ecf67cc3a7024cbef87`](https://copy.tgharbor.fyi/wallets/0x2409b56bc79c86c494152ecf67cc3a7024cbef87/) † | Intraday | $26,661 | 27.2% | 40.1 | n/a | 7.6 (moderate) | 33/65 |
| 17 | [`0xd0b1b1b4f84951d9495274cfc23a0970a74371af`](https://copy.tgharbor.fyi/wallets/0xd0b1b1b4f84951d9495274cfc23a0970a74371af/) | Intraday | $22,238 | 28.0% | 0.0 | n/a | 3.2 (low) | 5/65 |
| 18 | [`0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1`](https://copy.tgharbor.fyi/wallets/0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1/) | Intraday | $21,017 | 14.5% | 48.4 | n/a | 0.7 (low) | 36/65 |
| 19 | [`0x1fd88144411556d2dbc756a75f3e87e3b4c3c629`](https://copy.tgharbor.fyi/wallets/0x1fd88144411556d2dbc756a75f3e87e3b4c3c629/) | Swing | $19,767 | 5.6% | 9.9 | n/a | 2.2 (low) | 11/65 |
| 20 | [`0xa249e2eaa1d40081700c87809fda89fd64ebb605`](https://copy.tgharbor.fyi/wallets/0xa249e2eaa1d40081700c87809fda89fd64ebb605/) | Intraday | $18,060 | 25.4% | 3.5 | n/a | 4.3 (low) | 30/65 |
| 21 | [`0xe72c907c89a989a65e369f8c57b24516ef6040c6`](https://copy.tgharbor.fyi/wallets/0xe72c907c89a989a65e369f8c57b24516ef6040c6/) † | Swing | $16,726 | 15.4% | 13.1 | n/a | 11.6 (moderate) | 5/65 |
| 22 | [`0xa3b04fafea87415ef93de279d5bc3a7a190064d9`](https://copy.tgharbor.fyi/wallets/0xa3b04fafea87415ef93de279d5bc3a7a190064d9/) | Swing | $10,853 | 22.0% | 0.0 | n/a | 7.2 (moderate) | 11/65 |
| 23 | [`0x37f1fb49d88b588eb626c67c67f3db10e3674eb9`](https://copy.tgharbor.fyi/wallets/0x37f1fb49d88b588eb626c67c67f3db10e3674eb9/) | Intraday | $10,049 | 15.3% | 54.7 | 8.8 h | 16.2 (high) | 23/65 |
| 24 | [`0xec9748bfa24a408e05705e4cf5290076c4a7e270`](https://copy.tgharbor.fyi/wallets/0xec9748bfa24a408e05705e4cf5290076c4a7e270/) † | Intraday | $8,110 | 29.1% | 21.9 | n/a | 18.2 (high) | 16/65 |
| 25 | [`0xae8022eb8574711c09e266ff739092e58b98d5c1`](https://copy.tgharbor.fyi/wallets/0xae8022eb8574711c09e266ff739092e58b98d5c1/) | Swing | $7,880 | 2.8% | 0.0 | n/a | 4.0 (low) | 44/65 |

† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. `ineligible_reason` in `data/wallets.json` says why.

### Copy Cost & 65-Day Track Record

- **Copy cost** is the estimated fee for mirroring every trade in proportion, in basis points of equity per day: `turnover_30d × 7.5 / 30`. The 7.5 bps are the 4.5 bps Hyperliquid taker fee plus the 3 bps builder fee. Low is ≤ 5, moderate ≤ 15 and high > 15. Slippage and funding come on top.
- **Days in list** counts on how many of the 65 daily lists kept by CopyHarbor the wallet was tracked, as copyable or as filtered. It says how long the wallet has been observed, not how well it traded.

Each address links to the wallet report with these figures. To set up a copy, open `https://copy.tgharbor.fyi/app/?wallets=<address>`, for example [with one wallet from this table](https://copy.tgharbor.fyi/app/?wallets=0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315).

## Filtered Uncopyable / HFT Wallets

These wallets make money, but a follower would struggle to get the same trades at similar prices.

| Address | Reason | 30d PnL | Fills/day | Median Hold | Turnover |
| --- | --- | ---: | ---: | ---: | ---: |
| [`0xd0519272eaa0eb0d024b48342e83d237938a9450`](https://copy.tgharbor.fyi/wallets/0xd0519272eaa0eb0d024b48342e83d237938a9450/) | High-frequency / scalper: 198.6 fills/day (filter: 100 or more) | $240,061 | 198.6 | n/a | 0.8x |
| [`0xf736381cd7d51e8584eb22571a8d1e267f1bec5a`](https://copy.tgharbor.fyi/wallets/0xf736381cd7d51e8584eb22571a8d1e267f1bec5a/) | High-frequency / scalper: 110.9 fills/day (filter: 100 or more) | $170,177 | 110.9 | n/a | 3.8x |
| [`0xad4e801ff1bf05878dc46ba642274734394f67f5`](https://copy.tgharbor.fyi/wallets/0xad4e801ff1bf05878dc46ba642274734394f67f5/) | High-frequency / scalper: 178.6 fills/day (filter: 100 or more) | $138,949 | 178.6 | n/a | 93.1x |
| [`0xf3541e18b5660c9dc4906a5cd396ef1dc9295105`](https://copy.tgharbor.fyi/wallets/0xf3541e18b5660c9dc4906a5cd396ef1dc9295105/) | High-frequency / scalper: 151.1 fills/day (filter: 100 or more) | $136,492 | 151.1 | 20.6 h | 33.4x |
| [`0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b`](https://copy.tgharbor.fyi/wallets/0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b/) | High-frequency / scalper: 232.1 fills/day (filter: 100 or more) | $93,865 | 232.1 | 2.0 h | 66.8x |
| [`0x5db839eb1bb04158e3029ccad438edc90542f5d0`](https://copy.tgharbor.fyi/wallets/0x5db839eb1bb04158e3029ccad438edc90542f5d0/) | High turnover: 30-day volume 158.3x account value (filter: over 120x) | $90,819 | 0.0 | n/a | 158.3x |
| [`0xa032b3cd56e42d1484a88b25828c89eb2f037703`](https://copy.tgharbor.fyi/wallets/0xa032b3cd56e42d1484a88b25828c89eb2f037703/) | High-frequency / scalper: 144.2 fills/day (filter: 100 or more), 30-day volume 191.1x account value (filter: over 120x) | $48,299 | 144.2 | 3.2 h | 191.1x |
| [`0x505d981b8d0df243f06f8a8b49d7d514dab98552`](https://copy.tgharbor.fyi/wallets/0x505d981b8d0df243f06f8a8b49d7d514dab98552/) | Short holding time: median hold 0.3m (filter: under 30m) | $46,523 | 5.8 | 0.3 min | 47.2x |
| [`0x3923ef072f51e306f8c9b9e91adb7bc920da0dab`](https://copy.tgharbor.fyi/wallets/0x3923ef072f51e306f8c9b9e91adb7bc920da0dab/) | High-frequency / scalper: 161.7 fills/day (filter: 100 or more) | $46,432 | 161.7 | 11.7 h | 98.1x |
| [`0x487c7898c8c8362cf709fd468090a457a5b7b808`](https://copy.tgharbor.fyi/wallets/0x487c7898c8c8362cf709fd468090a457a5b7b808/) | High-frequency / scalper: 223.0 fills/day (filter: 100 or more) | $44,943 | 223.0 | 24.0 h | 7.1x |
| [`0xd74da9d828888f0b128c292b0ad5a5aca43e5e32`](https://copy.tgharbor.fyi/wallets/0xd74da9d828888f0b128c292b0ad5a5aca43e5e32/) | High-frequency / scalper: 122.5 fills/day (filter: 100 or more) | $42,012 | 122.5 | n/a | 67.3x |
| [`0xffcabb8d949f7ae1ea31f9085b66b582c78600a3`](https://copy.tgharbor.fyi/wallets/0xffcabb8d949f7ae1ea31f9085b66b582c78600a3/) | High-frequency / scalper: 249.0 fills/day (filter: 100 or more), 30-day volume 217.4x account value (filter: over 120x) | $33,651 | 249.0 | 3.7 h | 217.4x |
| [`0x79bf38b6364457a32be11763ca3c8c2a658ff829`](https://copy.tgharbor.fyi/wallets/0x79bf38b6364457a32be11763ca3c8c2a658ff829/) | High-frequency / scalper: 326.9 fills/day (filter: 100 or more) | $32,038 | 326.9 | 21.5 h | 7.7x |
| [`0x54aace618f57ae4ddda372f4fa5bef3162b5f406`](https://copy.tgharbor.fyi/wallets/0x54aace618f57ae4ddda372f4fa5bef3162b5f406/) | High-frequency / scalper: 212.5 fills/day (filter: 100 or more) | $29,959 | 212.5 | n/a | 21.9x |
| [`0x660e0670d461913ccea270fd357ce1f8bd656290`](https://copy.tgharbor.fyi/wallets/0x660e0670d461913ccea270fd357ce1f8bd656290/) | High-frequency / scalper: 115.1 fills/day (filter: 100 or more), 30-day volume 177.5x account value (filter: over 120x) | $21,957 | 115.1 | 31.2 min | 177.4x |
| [`0xba49b2e0ac439011898613b7f2191b6f7c5c94aa`](https://copy.tgharbor.fyi/wallets/0xba49b2e0ac439011898613b7f2191b6f7c5c94aa/) | High-frequency / scalper: 206.4 fills/day (filter: 100 or more) | $19,540 | 206.4 | 9.7 h | 17.3x |
| [`0x91344baffce7b403d57a6d7260f500a4d501f73b`](https://copy.tgharbor.fyi/wallets/0x91344baffce7b403d57a6d7260f500a4d501f73b/) | High-frequency / scalper: 119.3 fills/day (filter: 100 or more), median hold 4.3m (filter: under 30m) | $17,615 | 119.3 | 4.3 min | 22.2x |
| [`0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a`](https://copy.tgharbor.fyi/wallets/0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a/) | High-frequency / scalper: 179.8 fills/day (filter: 100 or more) | $15,008 | 179.8 | n/a | 44.4x |
| [`0x3d97425303dc382923335758f7524a0ef1b970d5`](https://copy.tgharbor.fyi/wallets/0x3d97425303dc382923335758f7524a0ef1b970d5/) | High-frequency / scalper: 287.9 fills/day (filter: 100 or more) | $13,562 | 287.9 | 18.5 h | 53.5x |
| [`0xea0594728a9de43d8c48a88e92d981ee0c375032`](https://copy.tgharbor.fyi/wallets/0xea0594728a9de43d8c48a88e92d981ee0c375032/) | High-frequency / scalper: 190.1 fills/day (filter: 100 or more) | $9,830 | 190.1 | 5.7 h | 41.0x |
| [`0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb`](https://copy.tgharbor.fyi/wallets/0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb/) | Short holding time: median hold 0.1m (filter: under 30m) | $7,891 | 7.2 | 0.1 min | 27.4x |
| [`0x5ab8f4c10464d226f7cca2213302c7aadce455ef`](https://copy.tgharbor.fyi/wallets/0x5ab8f4c10464d226f7cca2213302c7aadce455ef/) | High-frequency / scalper: 215.6 fills/day (filter: 100 or more), 30-day volume 134.9x account value (filter: over 120x) | $6,926 | 215.6 | 16.3 h | 134.9x |
| [`0x4675a6d0920adb300242db2d3de125623d0e5ec5`](https://copy.tgharbor.fyi/wallets/0x4675a6d0920adb300242db2d3de125623d0e5ec5/) | High-frequency / scalper: 141.6 fills/day (filter: 100 or more), 30-day volume 125.0x account value (filter: over 120x) | $6,495 | 141.6 | n/a | 125.0x |
| [`0xe2fd082c60f82799803ef5e6095e46f4c57ee184`](https://copy.tgharbor.fyi/wallets/0xe2fd082c60f82799803ef5e6095e46f4c57ee184/) | Short holding time: median hold 19.7m (filter: under 30m) | $5,958 | 80.4 | 19.7 min | 31.2x |
| [`0x34ffa20a0893afb2c186864df704a8f5b0add738`](https://copy.tgharbor.fyi/wallets/0x34ffa20a0893afb2c186864df704a8f5b0add738/) | Short holding time: median hold 0.1m (filter: under 30m) | $5,911 | 91.5 | 0.1 min | 58.4x |
| [`0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245`](https://copy.tgharbor.fyi/wallets/0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245/) | Short holding time: median hold 13.3m (filter: under 30m) | $161 | 42.5 | 13.3 min | 53.4x |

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
- **A missing value does not fail a rule, except for the account value.** 22 of the 30 copyable wallets here have no measured median hold. They passed on the other rules only.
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

The new columns are empty when the feed does not have the value. In `data/wallets.json`, `counts.no_capital` is the number of filtered wallets without capital, and `ineligible_reason` says `filtered: no capital` for them.

## License and attribution

The dataset is free to use, commercial use included, under [CC BY 4.0](LICENSE). Credit it as `CopyHarbor (https://copy.tgharbor.fyi)`, with a link where the format allows one.

## Links

- [All wallet reports](https://copy.tgharbor.fyi/wallets/)
- [Hyperliquid copyability report, December 2026](https://copy.tgharbor.fyi/reports/hyperliquid-copyability-2026-12/)
- [Wallet scanner](https://copy.tgharbor.fyi/scanner/): check any address, tracked or not. It reads the latest 200 fills and uses its own rules, so its verdict can differ from this list
- [ivanEremeev00/hypertape](https://github.com/ivanEremeev00/hypertape): the open-source copy-trading engine and MCP server
- [Request a wallet check](https://github.com/ivanEremeev00/hypertape/discussions/2)

The files are rebuilt every day by [`scripts/update_dataset.py`](scripts/update_dataset.py) from the [public feed](https://copy.tgharbor.fyi/feed/wallets.json).

CopyHarbor is not affiliated with Hyperliquid. Past results do not predict returns, copy trading can lose money, and nothing here is financial advice.
