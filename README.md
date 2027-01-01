# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied fill.

This repository is a daily snapshot of the wallets behind that leaderboard: the ones that trade slowly enough to be copied, and the ones filtered out because they trade too fast, turn over too much or have no capital.

**Snapshot date: 2027-01-01 — 55 tracked wallets: 24 copyable (10 Swing, 14 Intraday), 31 filtered (56.4%): 31 HFT/Scalp/Turnover, 0 no capital.**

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

## Top 24 Copyable Wallets

Sorted by 30-day PnL. Each address links to its report.

| Rank | Address | Style | 30d PnL | Max DD | Fills/day | Median Hold | Copy Cost (bps/d) | Days in List |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | [`0x28595150c2e47d8291d994883fac8fe501efd3d8`](https://copy.tgharbor.fyi/wallets/0x28595150c2e47d8291d994883fac8fe501efd3d8/) | Intraday | $472,931 | 34.9% | 27.7 | n/a | 0.6 (low) | 21/64 |
| 2 | [`0xb7124430f4d51d93f038ac793faa46767403bc5c`](https://copy.tgharbor.fyi/wallets/0xb7124430f4d51d93f038ac793faa46767403bc5c/) | Swing | $152,939 | 10.0% | 0.0 | n/a | 4.3 (low) | 14/64 |
| 3 | [`0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b`](https://copy.tgharbor.fyi/wallets/0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b/) | Intraday | $91,567 | 33.7% | 60.7 | 4.9 h | 17.3 (high) | 42/64 |
| 4 | [`0x1eade926f85b910cc558c6f014ca65bf7f0f9f72`](https://copy.tgharbor.fyi/wallets/0x1eade926f85b910cc558c6f014ca65bf7f0f9f72/) | Intraday | $87,444 | 33.8% | 35.4 | n/a | 3.8 (low) | 10/64 |
| 5 | [`0x4494157045051687b7078a18206b43ca399dd040`](https://copy.tgharbor.fyi/wallets/0x4494157045051687b7078a18206b43ca399dd040/) | Intraday | $82,368 | 29.8% | 0.0 | n/a | 3.5 (low) | 25/64 |
| 6 | [`0x9e7c76c94eb64683377381a88c597421ff324edf`](https://copy.tgharbor.fyi/wallets/0x9e7c76c94eb64683377381a88c597421ff324edf/) | Swing | $81,118 | 24.1% | 0.7 | n/a | 8.1 (moderate) | 5/64 |
| 7 | [`0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f`](https://copy.tgharbor.fyi/wallets/0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f/) † | Intraday | $79,154 | 33.1% | 71.4 | n/a | 1.5 (low) | 9/64 |
| 8 | [`0x27a3144d9d1acdec3b6bcef17693f7bdbc3d044b`](https://copy.tgharbor.fyi/wallets/0x27a3144d9d1acdec3b6bcef17693f7bdbc3d044b/) † | Swing | $49,319 | 21.4% | 0.0 | n/a | 1.8 (low) | 14/64 |
| 9 | [`0xb49b7711955d872115e96b8413490f6757867a9f`](https://copy.tgharbor.fyi/wallets/0xb49b7711955d872115e96b8413490f6757867a9f/) | Intraday | $44,189 | 30.4% | 0.0 | n/a | 5.1 (moderate) | 6/64 |
| 10 | [`0xa8e1f3e89acd77bcbee496e2200412ed3f89b854`](https://copy.tgharbor.fyi/wallets/0xa8e1f3e89acd77bcbee496e2200412ed3f89b854/) | Intraday | $43,315 | 19.2% | 63.5 | n/a | 5.9 (moderate) | 20/64 |
| 11 | [`0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed`](https://copy.tgharbor.fyi/wallets/0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed/) | Intraday | $30,363 | 31.9% | 75.4 | 12.7 h | 5.7 (moderate) | 15/64 |
| 12 | [`0x9cfd5c45334201f50156a923c93a4a64a857b19b`](https://copy.tgharbor.fyi/wallets/0x9cfd5c45334201f50156a923c93a4a64a857b19b/) | Swing | $30,141 | 16.8% | 0.0 | n/a | 1.6 (low) | 15/64 |
| 13 | [`0x403d3b21ba8bef93b93460d7ac778c4cce52bc16`](https://copy.tgharbor.fyi/wallets/0x403d3b21ba8bef93b93460d7ac778c4cce52bc16/) | Intraday | $28,395 | 23.6% | 70.0 | n/a | 7.1 (moderate) | 9/64 |
| 14 | [`0xd0b1b1b4f84951d9495274cfc23a0970a74371af`](https://copy.tgharbor.fyi/wallets/0xd0b1b1b4f84951d9495274cfc23a0970a74371af/) | Intraday | $24,584 | 31.3% | 94.9 | n/a | 3.5 (low) | 4/64 |
| 15 | [`0x2409b56bc79c86c494152ecf67cc3a7024cbef87`](https://copy.tgharbor.fyi/wallets/0x2409b56bc79c86c494152ecf67cc3a7024cbef87/) † | Intraday | $22,171 | 26.5% | 22.4 | n/a | 7.5 (moderate) | 32/64 |
| 16 | [`0xa249e2eaa1d40081700c87809fda89fd64ebb605`](https://copy.tgharbor.fyi/wallets/0xa249e2eaa1d40081700c87809fda89fd64ebb605/) | Swing | $20,697 | 24.6% | 7.1 | n/a | 4.7 (low) | 29/64 |
| 17 | [`0xe72c907c89a989a65e369f8c57b24516ef6040c6`](https://copy.tgharbor.fyi/wallets/0xe72c907c89a989a65e369f8c57b24516ef6040c6/) † | Intraday | $20,242 | 13.6% | 46.3 | 2.2 h | 11.6 (moderate) | 4/64 |
| 18 | [`0xa3b04fafea87415ef93de279d5bc3a7a190064d9`](https://copy.tgharbor.fyi/wallets/0xa3b04fafea87415ef93de279d5bc3a7a190064d9/) | Swing | $10,853 | 22.0% | 0.0 | n/a | 7.2 (moderate) | 10/64 |
| 19 | [`0xe84dcc9febd47c41583a7274ebbc06f2f0b12bb6`](https://copy.tgharbor.fyi/wallets/0xe84dcc9febd47c41583a7274ebbc06f2f0b12bb6/) † | Intraday | $9,006 | 32.2% | 68.2 | n/a | 1.4 (low) | 61/64 |
| 20 | [`0x16f1195cae5d500c7d8f419e3b15185a14470cbf`](https://copy.tgharbor.fyi/wallets/0x16f1195cae5d500c7d8f419e3b15185a14470cbf/) † | Swing | $5,337 | 1.7% | 0.0 | n/a | 11.2 (moderate) | 3/64 |
| 21 | [`0x7fd10d40f898005a3cfdbd5a366f37431118db88`](https://copy.tgharbor.fyi/wallets/0x7fd10d40f898005a3cfdbd5a366f37431118db88/) † | Swing | $5,099 | 24.8% | 2.6 | 6.6 h | 9.8 (moderate) | 8/64 |
| 22 | [`0x521a0fb852a4ead9bc5f8bfe8394442aa02aa11e`](https://copy.tgharbor.fyi/wallets/0x521a0fb852a4ead9bc5f8bfe8394442aa02aa11e/) | Intraday | $3,320 | 16.4% | 43.9 | 1.3 h | 4.7 (low) | 27/64 |
| 23 | [`0xe28ed3bbee0bd2759c2dd9e6421d7441d2634f51`](https://copy.tgharbor.fyi/wallets/0xe28ed3bbee0bd2759c2dd9e6421d7441d2634f51/) | Swing | $2,722 | 17.6% | 11.6 | 5.8 h | 5.1 (moderate) | 33/64 |
| 24 | [`0x95dc4220b6e8be23079e55f7809ac60f514f9a0c`](https://copy.tgharbor.fyi/wallets/0x95dc4220b6e8be23079e55f7809ac60f514f9a0c/) | Swing | $1,879 | 6.8% | 14.0 | 2.0 h | 10.4 (moderate) | 35/64 |

† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. `ineligible_reason` in `data/wallets.json` says why.

### Copy Cost & 64-Day Track Record

- **Copy cost** is the estimated fee for mirroring every trade in proportion, in basis points of equity per day: `turnover_30d × 7.5 / 30`. The 7.5 bps are the 4.5 bps Hyperliquid taker fee plus the 3 bps builder fee. Low is ≤ 5, moderate ≤ 15 and high > 15. Slippage and funding come on top.
- **Days in list** counts on how many of the 64 daily lists kept by CopyHarbor the wallet was tracked, as copyable or as filtered. It says how long the wallet has been observed, not how well it traded.

Each address links to the wallet report with these figures. To set up a copy, open `https://copy.tgharbor.fyi/app/?wallets=<address>`, for example [with one wallet from this table](https://copy.tgharbor.fyi/app/?wallets=0x28595150c2e47d8291d994883fac8fe501efd3d8).

## Filtered Uncopyable / HFT Wallets

These wallets make money, but a follower would struggle to get the same trades at similar prices.

| Address | Reason | 30d PnL | Fills/day | Median Hold | Turnover |
| --- | --- | ---: | ---: | ---: | ---: |
| [`0xda3768e9299e1fd81708ec030dac5ea37125f7b5`](https://copy.tgharbor.fyi/wallets/0xda3768e9299e1fd81708ec030dac5ea37125f7b5/) | High-frequency / scalper: 215.8 fills/day (filter: 100 or more) | $3,999,099 | 215.8 | 6.0 h | 10.6x |
| [`0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315`](https://copy.tgharbor.fyi/wallets/0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315/) | High-frequency / scalper: 137.8 fills/day (filter: 100 or more) | $579,049 | 137.8 | n/a | 9.5x |
| [`0xeaad1c358354a51ef09265f1b64d6c562d943c26`](https://copy.tgharbor.fyi/wallets/0xeaad1c358354a51ef09265f1b64d6c562d943c26/) | High-frequency / scalper: 405.9 fills/day (filter: 100 or more) | $205,694 | 405.9 | n/a | 1.8x |
| [`0x591dc00caa73658b99cbd5398484cf5e833dc3d5`](https://copy.tgharbor.fyi/wallets/0x591dc00caa73658b99cbd5398484cf5e833dc3d5/) | Short holding time: median hold 1.0m (filter: under 30m) | $181,401 | 73.6 | 1 min | 18.1x |
| [`0x188f2447f7517f46a6c617aecf950b740cd8eb98`](https://copy.tgharbor.fyi/wallets/0x188f2447f7517f46a6c617aecf950b740cd8eb98/) | High-frequency / scalper: 141.6 fills/day (filter: 100 or more) | $168,574 | 141.6 | n/a | 19.5x |
| [`0xf736381cd7d51e8584eb22571a8d1e267f1bec5a`](https://copy.tgharbor.fyi/wallets/0xf736381cd7d51e8584eb22571a8d1e267f1bec5a/) | High-frequency / scalper: 334.2 fills/day (filter: 100 or more) | $157,153 | 334.2 | n/a | 3.8x |
| [`0xf3541e18b5660c9dc4906a5cd396ef1dc9295105`](https://copy.tgharbor.fyi/wallets/0xf3541e18b5660c9dc4906a5cd396ef1dc9295105/) | High-frequency / scalper: 342.9 fills/day (filter: 100 or more) | $136,492 | 342.9 | 20.6 h | 32.5x |
| [`0xad4e801ff1bf05878dc46ba642274734394f67f5`](https://copy.tgharbor.fyi/wallets/0xad4e801ff1bf05878dc46ba642274734394f67f5/) | High-frequency / scalper: 317.1 fills/day (filter: 100 or more) | $125,216 | 317.1 | n/a | 94.3x |
| [`0x5db839eb1bb04158e3029ccad438edc90542f5d0`](https://copy.tgharbor.fyi/wallets/0x5db839eb1bb04158e3029ccad438edc90542f5d0/) | High turnover: 30-day volume 191.4x account value (filter: over 120x) | $103,736 | 0.0 | n/a | 191.4x |
| [`0x6e9c76b40310cae8c7f9f6b93f33d56a59651ab3`](https://copy.tgharbor.fyi/wallets/0x6e9c76b40310cae8c7f9f6b93f33d56a59651ab3/) | High-frequency / scalper: 182.7 fills/day (filter: 100 or more) | $68,855 | 182.7 | 7.9 h | 14.8x |
| [`0x413c2724b62975c18b1415650f998a8f0a67886c`](https://copy.tgharbor.fyi/wallets/0x413c2724b62975c18b1415650f998a8f0a67886c/) | High-frequency / scalper: 351.3 fills/day (filter: 100 or more) | $59,127 | 351.3 | n/a | 0.5x |
| [`0x3923ef072f51e306f8c9b9e91adb7bc920da0dab`](https://copy.tgharbor.fyi/wallets/0x3923ef072f51e306f8c9b9e91adb7bc920da0dab/) | High-frequency / scalper: 312.8 fills/day (filter: 100 or more) | $50,691 | 312.8 | 54.7 min | 93.8x |
| [`0xd74da9d828888f0b128c292b0ad5a5aca43e5e32`](https://copy.tgharbor.fyi/wallets/0xd74da9d828888f0b128c292b0ad5a5aca43e5e32/) | High-frequency / scalper: 216.6 fills/day (filter: 100 or more) | $45,373 | 216.6 | n/a | 62.5x |
| [`0x487c7898c8c8362cf709fd468090a457a5b7b808`](https://copy.tgharbor.fyi/wallets/0x487c7898c8c8362cf709fd468090a457a5b7b808/) | High-frequency / scalper: 235.2 fills/day (filter: 100 or more) | $39,304 | 235.2 | 24.1 h | 7.1x |
| [`0xffcabb8d949f7ae1ea31f9085b66b582c78600a3`](https://copy.tgharbor.fyi/wallets/0xffcabb8d949f7ae1ea31f9085b66b582c78600a3/) | High-frequency / scalper: 171.6 fills/day (filter: 100 or more), 30-day volume 218.8x account value (filter: over 120x) | $31,045 | 171.6 | 9.6 h | 218.8x |
| [`0x660e0670d461913ccea270fd357ce1f8bd656290`](https://copy.tgharbor.fyi/wallets/0x660e0670d461913ccea270fd357ce1f8bd656290/) | High-frequency / scalper: 234.3 fills/day (filter: 100 or more), median hold 17.6m (filter: under 30m), 30-day volume 181.5x account value (filter: over 120x) | $21,868 | 234.3 | 17.6 min | 181.5x |
| [`0x1fd88144411556d2dbc756a75f3e87e3b4c3c629`](https://copy.tgharbor.fyi/wallets/0x1fd88144411556d2dbc756a75f3e87e3b4c3c629/) | High-frequency / scalper: 102.8 fills/day (filter: 100 or more), median hold 4.9m (filter: under 30m) | $21,684 | 102.8 | 4.9 min | 8.8x |
| [`0x91344baffce7b403d57a6d7260f500a4d501f73b`](https://copy.tgharbor.fyi/wallets/0x91344baffce7b403d57a6d7260f500a4d501f73b/) | High-frequency / scalper: 132.0 fills/day (filter: 100 or more), median hold 0.5m (filter: under 30m) | $17,751 | 132.0 | 0.5 min | 21.4x |
| [`0x3d97425303dc382923335758f7524a0ef1b970d5`](https://copy.tgharbor.fyi/wallets/0x3d97425303dc382923335758f7524a0ef1b970d5/) | High-frequency / scalper: 164.0 fills/day (filter: 100 or more) | $13,414 | 164.0 | 53 min | 53.6x |
| [`0x54aace618f57ae4ddda372f4fa5bef3162b5f406`](https://copy.tgharbor.fyi/wallets/0x54aace618f57ae4ddda372f4fa5bef3162b5f406/) | High-frequency / scalper: 245.5 fills/day (filter: 100 or more) | $13,355 | 245.5 | n/a | 25.9x |
| [`0x5ab8f4c10464d226f7cca2213302c7aadce455ef`](https://copy.tgharbor.fyi/wallets/0x5ab8f4c10464d226f7cca2213302c7aadce455ef/) | High-frequency / scalper: 226.3 fills/day (filter: 100 or more), 30-day volume 135.7x account value (filter: over 120x) | $11,855 | 226.3 | 8.9 h | 135.7x |
| [`0x4675a6d0920adb300242db2d3de125623d0e5ec5`](https://copy.tgharbor.fyi/wallets/0x4675a6d0920adb300242db2d3de125623d0e5ec5/) | High-frequency / scalper: 109.8 fills/day (filter: 100 or more), 30-day volume 255.3x account value (filter: over 120x) | $11,344 | 109.8 | n/a | 255.3x |
| [`0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb`](https://copy.tgharbor.fyi/wallets/0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb/) | Short holding time: median hold 0.1m (filter: under 30m) | $10,996 | 52.5 | 0.1 min | 28.9x |
| [`0xea0594728a9de43d8c48a88e92d981ee0c375032`](https://copy.tgharbor.fyi/wallets/0xea0594728a9de43d8c48a88e92d981ee0c375032/) | High-frequency / scalper: 207.2 fills/day (filter: 100 or more) | $9,810 | 207.2 | 16.5 h | 42.2x |
| [`0x723fe6e68bced0a7029d336ba84d5e08080fd5d9`](https://copy.tgharbor.fyi/wallets/0x723fe6e68bced0a7029d336ba84d5e08080fd5d9/) | Short holding time: median hold 0.0m (filter: under 30m) | $9,081 | 4.4 | 0 min | 39.0x |
| [`0xae8022eb8574711c09e266ff739092e58b98d5c1`](https://copy.tgharbor.fyi/wallets/0xae8022eb8574711c09e266ff739092e58b98d5c1/) | Short holding time: median hold 0.0m (filter: under 30m) | $8,392 | 11.1 | 0 min | 16.2x |
| [`0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1`](https://copy.tgharbor.fyi/wallets/0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1/) | High-frequency / scalper: 222.9 fills/day (filter: 100 or more) | $6,493 | 222.9 | n/a | 2.7x |
| [`0x4705a4aac31c2e7988c6e60152fe26c2c7252f71`](https://copy.tgharbor.fyi/wallets/0x4705a4aac31c2e7988c6e60152fe26c2c7252f71/) | High-frequency / scalper: 193.0 fills/day (filter: 100 or more) | $4,174 | 193.0 | 13.9 h | 19.6x |
| [`0xe2fd082c60f82799803ef5e6095e46f4c57ee184`](https://copy.tgharbor.fyi/wallets/0xe2fd082c60f82799803ef5e6095e46f4c57ee184/) | High-frequency / scalper: 168.0 fills/day (filter: 100 or more), median hold 9.3m (filter: under 30m) | $1,970 | 168.0 | 9.3 min | 31.5x |
| [`0x0b1c3722b601d811edc9fff00320a33cb78d83f0`](https://copy.tgharbor.fyi/wallets/0x0b1c3722b601d811edc9fff00320a33cb78d83f0/) | High-frequency / scalper: 163.5 fills/day (filter: 100 or more) | $1,115 | 163.5 | 3.1 h | 51.2x |
| [`0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245`](https://copy.tgharbor.fyi/wallets/0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245/) | High-frequency / scalper: 176.7 fills/day (filter: 100 or more) | $161 | 176.7 | 40.1 min | 53.5x |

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
- **A missing value does not fail a rule, except for the account value.** 17 of the 24 copyable wallets here have no measured median hold. They passed on the other rules only.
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
