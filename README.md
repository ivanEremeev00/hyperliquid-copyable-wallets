# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied fill.

This repository is a daily snapshot of the wallets behind that leaderboard: the ones that trade slowly enough to be copied, and the ones filtered out because they trade too fast, turn over too much or have no capital.

**Snapshot date: 2026-12-30 — 67 tracked wallets: 37 copyable (16 Swing, 21 Intraday), 30 filtered (44.8%): 30 HFT/Scalp/Turnover, 0 no capital.**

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
| 1 | [`0x28595150c2e47d8291d994883fac8fe501efd3d8`](https://copy.tgharbor.fyi/wallets/0x28595150c2e47d8291d994883fac8fe501efd3d8/) | Swing | $484,539 | 15.0% | 0.0 | n/a | 0.7 (low) | 18/61 |
| 2 | [`0xb7124430f4d51d93f038ac793faa46767403bc5c`](https://copy.tgharbor.fyi/wallets/0xb7124430f4d51d93f038ac793faa46767403bc5c/) | Swing | $431,815 | 10.0% | 0.0 | n/a | 3.8 (low) | 12/61 |
| 3 | [`0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548`](https://copy.tgharbor.fyi/wallets/0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548/) | Swing | $378,460 | 12.8% | 0.0 | n/a | 2.8 (low) | 8/61 |
| 4 | [`0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed`](https://copy.tgharbor.fyi/wallets/0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed/) | Intraday | $184,655 | 31.9% | 55.3 | 8.0 h | 6.1 (moderate) | 12/61 |
| 5 | [`0x025c62433ecf89ed45edf7f41bf05318204d0b2b`](https://copy.tgharbor.fyi/wallets/0x025c62433ecf89ed45edf7f41bf05318204d0b2b/) † | Swing | $165,962 | 24.4% | 0.0 | n/a | 1.2 (low) | 4/61 |
| 6 | [`0x6041f881358c71d64bc9253c9ba0391df69f7d98`](https://copy.tgharbor.fyi/wallets/0x6041f881358c71d64bc9253c9ba0391df69f7d98/) | Swing | $131,420 | 24.0% | 0.0 | n/a | 0.3 (low) | 15/61 |
| 7 | [`0x08a57ec956999eda3641ef64e513bf18899d3102`](https://copy.tgharbor.fyi/wallets/0x08a57ec956999eda3641ef64e513bf18899d3102/) | Swing | $103,954 | 23.3% | 2.7 | n/a | 11.1 (moderate) | 3/61 |
| 8 | [`0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b`](https://copy.tgharbor.fyi/wallets/0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b/) | Intraday | $93,655 | 23.6% | 92.9 | 4.4 h | 23.3 (high) | 39/61 |
| 9 | [`0x4494157045051687b7078a18206b43ca399dd040`](https://copy.tgharbor.fyi/wallets/0x4494157045051687b7078a18206b43ca399dd040/) | Intraday | $64,280 | 31.5% | 0.7 | n/a | 3.9 (low) | 22/61 |
| 10 | [`0xd384ddec47fed92970ba3e18675202318ac22d1f`](https://copy.tgharbor.fyi/wallets/0xd384ddec47fed92970ba3e18675202318ac22d1f/) | Intraday | $59,009 | 14.0% | 4.5 | 4.0 h | 19.3 (high) | 17/61 |
| 11 | [`0x7d65d2077aea0cff472d40b9ebd759c39baafc33`](https://copy.tgharbor.fyi/wallets/0x7d65d2077aea0cff472d40b9ebd759c39baafc33/) | Intraday | $44,867 | 27.8% | 26.8 | n/a | 4.6 (low) | 1/61 |
| 12 | [`0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f`](https://copy.tgharbor.fyi/wallets/0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f/) † | Intraday | $42,632 | 33.4% | 70.2 | 6.9 h | 2.0 (low) | 6/61 |
| 13 | [`0xd74da9d828888f0b128c292b0ad5a5aca43e5e32`](https://copy.tgharbor.fyi/wallets/0xd74da9d828888f0b128c292b0ad5a5aca43e5e32/) | Intraday | $41,641 | 33.0% | 65.2 | n/a | 16.2 (high) | 16/61 |
| 14 | [`0x36f5e448c9cf0032551e58919cf4eabefcd742c1`](https://copy.tgharbor.fyi/wallets/0x36f5e448c9cf0032551e58919cf4eabefcd742c1/) † | Intraday | $40,608 | 29.4% | 37.5 | n/a | 0.3 (low) | 3/61 |
| 15 | [`0xdec53aa5b5b6ec2518814061b1ec72f6a26bb5b8`](https://copy.tgharbor.fyi/wallets/0xdec53aa5b5b6ec2518814061b1ec72f6a26bb5b8/) | Swing | $40,311 | 17.7% | 0.0 | n/a | 1.1 (low) | 23/61 |
| 16 | [`0x9730d8c06ae2a28bada2ca793f464657e9314833`](https://copy.tgharbor.fyi/wallets/0x9730d8c06ae2a28bada2ca793f464657e9314833/) | Intraday | $35,551 | 34.7% | 0.0 | n/a | 4.6 (low) | 11/61 |
| 17 | [`0xa249e2eaa1d40081700c87809fda89fd64ebb605`](https://copy.tgharbor.fyi/wallets/0xa249e2eaa1d40081700c87809fda89fd64ebb605/) | Swing | $35,321 | 17.5% | 1.5 | n/a | 4.9 (low) | 26/61 |
| 18 | [`0xb49b7711955d872115e96b8413490f6757867a9f`](https://copy.tgharbor.fyi/wallets/0xb49b7711955d872115e96b8413490f6757867a9f/) | Intraday | $30,638 | 30.4% | 87.4 | n/a | 5.5 (moderate) | 3/61 |
| 19 | [`0x9cfd5c45334201f50156a923c93a4a64a857b19b`](https://copy.tgharbor.fyi/wallets/0x9cfd5c45334201f50156a923c93a4a64a857b19b/) | Swing | $30,141 | 16.7% | 4.9 | n/a | 1.6 (low) | 12/61 |
| 20 | [`0x02650c0e46733dc67b052deae215ef3a1aae6532`](https://copy.tgharbor.fyi/wallets/0x02650c0e46733dc67b052deae215ef3a1aae6532/) | Swing | $28,060 | 20.9% | 0.0 | n/a | 8.3 (moderate) | 37/61 |
| 21 | [`0x1fd88144411556d2dbc756a75f3e87e3b4c3c629`](https://copy.tgharbor.fyi/wallets/0x1fd88144411556d2dbc756a75f3e87e3b4c3c629/) | Intraday | $23,025 | 5.6% | 48.2 | n/a | 1.8 (low) | 7/61 |
| 22 | [`0x564bbf08f4c190e12fb8317776925120c8305296`](https://copy.tgharbor.fyi/wallets/0x564bbf08f4c190e12fb8317776925120c8305296/) † | Swing | $22,467 | 14.5% | 21.5 | n/a | 1.2 (low) | 1/61 |
| 23 | [`0x2409b56bc79c86c494152ecf67cc3a7024cbef87`](https://copy.tgharbor.fyi/wallets/0x2409b56bc79c86c494152ecf67cc3a7024cbef87/) | Intraday | $21,630 | 30.1% | 66.2 | n/a | 7.6 (moderate) | 29/61 |
| 24 | [`0xef2ac5c3952a6917396e3a63eac93f4e2c692b42`](https://copy.tgharbor.fyi/wallets/0xef2ac5c3952a6917396e3a63eac93f4e2c692b42/) | Intraday | $20,483 | 32.1% | 0.0 | n/a | 11.3 (moderate) | 7/61 |
| 25 | [`0xf33364a83b6002d5070ec5fa31f5d9eb93572732`](https://copy.tgharbor.fyi/wallets/0xf33364a83b6002d5070ec5fa31f5d9eb93572732/) | Swing | $19,366 | 21.8% | 8.2 | n/a | 4.9 (low) | 8/61 |

† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. `ineligible_reason` in `data/wallets.json` says why.

### Copy Cost & 61-Day Track Record

- **Copy cost** is the estimated fee for mirroring every trade in proportion, in basis points of equity per day: `turnover_30d × 7.5 / 30`. The 7.5 bps are the 4.5 bps Hyperliquid taker fee plus the 3 bps builder fee. Low is ≤ 5, moderate ≤ 15 and high > 15. Slippage and funding come on top.
- **Days in list** counts on how many of the 61 daily lists kept by CopyHarbor the wallet was tracked, as copyable or as filtered. It says how long the wallet has been observed, not how well it traded.

Each address links to the wallet report with these figures. To set up a copy, open `https://copy.tgharbor.fyi/app/?wallets=<address>`, for example [with one wallet from this table](https://copy.tgharbor.fyi/app/?wallets=0x28595150c2e47d8291d994883fac8fe501efd3d8).

## Filtered Uncopyable / HFT Wallets

These wallets make money, but a follower would struggle to get the same trades at similar prices.

| Address | Reason | 30d PnL | Fills/day | Median Hold | Turnover |
| --- | --- | ---: | ---: | ---: | ---: |
| [`0x12f5f5ce07647f5e7bf9ea054ea119d1cbb85a9b`](https://copy.tgharbor.fyi/wallets/0x12f5f5ce07647f5e7bf9ea054ea119d1cbb85a9b/) | High turnover: 30-day volume 296.5x account value (filter: over 120x) | $533,913 | 0.0 | n/a | 296.5x |
| [`0xba4a366fb9fe27eb74d1c71500380589fa89aa5d`](https://copy.tgharbor.fyi/wallets/0xba4a366fb9fe27eb74d1c71500380589fa89aa5d/) | High turnover: 30-day volume 196.3x account value (filter: over 120x) | $464,335 | 0.0 | n/a | 196.3x |
| [`0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783`](https://copy.tgharbor.fyi/wallets/0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783/) | High-frequency / scalper: 280.2 fills/day (filter: 100 or more) | $341,198 | 280.2 | n/a | 26.4x |
| [`0x591dc00caa73658b99cbd5398484cf5e833dc3d5`](https://copy.tgharbor.fyi/wallets/0x591dc00caa73658b99cbd5398484cf5e833dc3d5/) | High-frequency / scalper: 143.2 fills/day (filter: 100 or more) | $161,201 | 143.2 | n/a | 16.1x |
| [`0x9b3462590c000fd968ed972cc78de2b035c4fd3c`](https://copy.tgharbor.fyi/wallets/0x9b3462590c000fd968ed972cc78de2b035c4fd3c/) | High-frequency / scalper: 439.2 fills/day (filter: 100 or more) | $159,745 | 439.2 | n/a | 17.5x |
| [`0x5db839eb1bb04158e3029ccad438edc90542f5d0`](https://copy.tgharbor.fyi/wallets/0x5db839eb1bb04158e3029ccad438edc90542f5d0/) | High turnover: 30-day volume 202.6x account value (filter: over 120x) | $115,369 | 12.2 | n/a | 202.6x |
| [`0x323f5af42fad4f877e84488b39443f42b964b88d`](https://copy.tgharbor.fyi/wallets/0x323f5af42fad4f877e84488b39443f42b964b88d/) | High turnover: 30-day volume 148.4x account value (filter: over 120x) | $85,087 | 44.1 | 22.3 h | 148.4x |
| [`0x9e7c76c94eb64683377381a88c597421ff324edf`](https://copy.tgharbor.fyi/wallets/0x9e7c76c94eb64683377381a88c597421ff324edf/) | High-frequency / scalper: 138.3 fills/day (filter: 100 or more) | $81,592 | 138.3 | n/a | 41.3x |
| [`0xf9e34df9b8d00d37cf3826d0255f124165b2e318`](https://copy.tgharbor.fyi/wallets/0xf9e34df9b8d00d37cf3826d0255f124165b2e318/) | High turnover: 30-day volume 154.8x account value (filter: over 120x) | $67,023 | 0.0 | n/a | 154.8x |
| [`0xccb8aae891ef4d158b0fc897e21d067904afb35c`](https://copy.tgharbor.fyi/wallets/0xccb8aae891ef4d158b0fc897e21d067904afb35c/) | High-frequency / scalper: 160.3 fills/day (filter: 100 or more) | $47,687 | 160.3 | 1.1 h | 117.7x |
| [`0x403d3b21ba8bef93b93460d7ac778c4cce52bc16`](https://copy.tgharbor.fyi/wallets/0x403d3b21ba8bef93b93460d7ac778c4cce52bc16/) | High-frequency / scalper: 120.3 fills/day (filter: 100 or more) | $45,697 | 120.3 | 3.7 h | 31.3x |
| [`0x3923ef072f51e306f8c9b9e91adb7bc920da0dab`](https://copy.tgharbor.fyi/wallets/0x3923ef072f51e306f8c9b9e91adb7bc920da0dab/) | High-frequency / scalper: 119.1 fills/day (filter: 100 or more) | $35,441 | 119.1 | 3.8 h | 65.3x |
| [`0xc45966de84b39355a3714f5511198789d8c2dfbe`](https://copy.tgharbor.fyi/wallets/0xc45966de84b39355a3714f5511198789d8c2dfbe/) | High-frequency / scalper: 159.8 fills/day (filter: 100 or more) | $31,305 | 159.8 | 5.2 h | 25.0x |
| [`0x487c7898c8c8362cf709fd468090a457a5b7b808`](https://copy.tgharbor.fyi/wallets/0x487c7898c8c8362cf709fd468090a457a5b7b808/) | High-frequency / scalper: 262.1 fills/day (filter: 100 or more) | $31,210 | 262.1 | 23.4 h | 7.0x |
| [`0x660e0670d461913ccea270fd357ce1f8bd656290`](https://copy.tgharbor.fyi/wallets/0x660e0670d461913ccea270fd357ce1f8bd656290/) | High-frequency / scalper: 127.7 fills/day (filter: 100 or more), 30-day volume 192.4x account value (filter: over 120x) | $25,395 | 127.7 | 45.6 min | 192.4x |
| [`0x4675a6d0920adb300242db2d3de125623d0e5ec5`](https://copy.tgharbor.fyi/wallets/0x4675a6d0920adb300242db2d3de125623d0e5ec5/) | High-frequency / scalper: 362.2 fills/day (filter: 100 or more), 30-day volume 156.8x account value (filter: over 120x) | $22,777 | 362.2 | 37.3 h | 156.8x |
| [`0x1cd311fc0d45fa4952e52d0d3db929443f0e0808`](https://copy.tgharbor.fyi/wallets/0x1cd311fc0d45fa4952e52d0d3db929443f0e0808/) | High-frequency / scalper: 324.4 fills/day (filter: 100 or more) | $16,806 | 324.4 | 40.1 min | 49.9x |
| [`0xe72c907c89a989a65e369f8c57b24516ef6040c6`](https://copy.tgharbor.fyi/wallets/0xe72c907c89a989a65e369f8c57b24516ef6040c6/) | Short holding time: median hold 1.9m (filter: under 30m) | $15,110 | 21.1 | 1.9 min | 44.6x |
| [`0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a`](https://copy.tgharbor.fyi/wallets/0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a/) | High-frequency / scalper: 141.2 fills/day (filter: 100 or more) | $12,722 | 141.2 | 23.4 h | 50.6x |
| [`0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb`](https://copy.tgharbor.fyi/wallets/0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb/) | Short holding time: median hold 1.0m (filter: under 30m) | $11,709 | 12.2 | 1 min | 27.2x |
| [`0x6fde95f9f7f7e5402bdaba710baf31bbc150107e`](https://copy.tgharbor.fyi/wallets/0x6fde95f9f7f7e5402bdaba710baf31bbc150107e/) | High-frequency / scalper: 488.3 fills/day (filter: 100 or more) | $11,176 | 488.3 | n/a | 85.4x |
| [`0x5ab8f4c10464d226f7cca2213302c7aadce455ef`](https://copy.tgharbor.fyi/wallets/0x5ab8f4c10464d226f7cca2213302c7aadce455ef/) | High-frequency / scalper: 285.0 fills/day (filter: 100 or more), 30-day volume 139.4x account value (filter: over 120x) | $10,918 | 285.0 | 13.5 h | 139.4x |
| [`0xa3b04fafea87415ef93de279d5bc3a7a190064d9`](https://copy.tgharbor.fyi/wallets/0xa3b04fafea87415ef93de279d5bc3a7a190064d9/) | High-frequency / scalper: 247.1 fills/day (filter: 100 or more) | $10,853 | 247.1 | 2.3 h | 28.9x |
| [`0xae8022eb8574711c09e266ff739092e58b98d5c1`](https://copy.tgharbor.fyi/wallets/0xae8022eb8574711c09e266ff739092e58b98d5c1/) | Short holding time: median hold 0.1m (filter: under 30m) | $9,579 | 34.2 | 0.1 min | 17.1x |
| [`0x723fe6e68bced0a7029d336ba84d5e08080fd5d9`](https://copy.tgharbor.fyi/wallets/0x723fe6e68bced0a7029d336ba84d5e08080fd5d9/) | Short holding time: median hold 0.8m (filter: under 30m) | $8,347 | 85.6 | 0.8 min | 43.4x |
| [`0x51a3ae53b422b6bf23393fa4c73081bd25d7f591`](https://copy.tgharbor.fyi/wallets/0x51a3ae53b422b6bf23393fa4c73081bd25d7f591/) | High-frequency / scalper: 151.2 fills/day (filter: 100 or more) | $7,235 | 151.2 | n/a | 43.4x |
| [`0x7fd10d40f898005a3cfdbd5a366f37431118db88`](https://copy.tgharbor.fyi/wallets/0x7fd10d40f898005a3cfdbd5a366f37431118db88/) | High-frequency / scalper: 170.9 fills/day (filter: 100 or more) | $6,234 | 170.9 | 3.3 h | 36.8x |
| [`0x95dc4220b6e8be23079e55f7809ac60f514f9a0c`](https://copy.tgharbor.fyi/wallets/0x95dc4220b6e8be23079e55f7809ac60f514f9a0c/) | High-frequency / scalper: 168.8 fills/day (filter: 100 or more), median hold 17.5m (filter: under 30m) | $2,184 | 168.8 | 17.5 min | 40.3x |
| [`0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245`](https://copy.tgharbor.fyi/wallets/0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245/) | High-frequency / scalper: 156.0 fills/day (filter: 100 or more) | $159 | 156.0 | 31.1 min | 48.1x |
| [`0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf`](https://copy.tgharbor.fyi/wallets/0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf/) | High turnover: 30-day volume 208.6x account value (filter: over 120x) | $0 | 0.0 | n/a | 208.6x |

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
- **A missing value does not fail a rule, except for the account value.** 30 of the 37 copyable wallets here have no measured median hold. They passed on the other rules only.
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
