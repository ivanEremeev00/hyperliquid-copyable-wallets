# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied fill.

This repository is a daily snapshot of the wallets behind that leaderboard: the ones that trade slowly enough to be copied, and the ones filtered out because they trade too fast, turn over too much or have no capital.

**Snapshot date: 2026-12-31 — 62 tracked wallets: 33 copyable (14 Swing, 19 Intraday), 29 filtered (46.8%): 29 HFT/Scalp/Turnover, 0 no capital.**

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
| 1 | [`0x803d77ff0fc1a2be003e74e04b6bec99dc8178f0`](https://copy.tgharbor.fyi/wallets/0x803d77ff0fc1a2be003e74e04b6bec99dc8178f0/) | Intraday | $2,065,451 | 34.7% | 31.8 | n/a | 0.2 (low) | 2/63 |
| 2 | [`0x1116b5fcc070945062e8879841c29807db373d0d`](https://copy.tgharbor.fyi/wallets/0x1116b5fcc070945062e8879841c29807db373d0d/) † | Intraday | $1,567,484 | 21.6% | 0.0 | n/a | 14.2 (moderate) | 6/63 |
| 3 | [`0x28595150c2e47d8291d994883fac8fe501efd3d8`](https://copy.tgharbor.fyi/wallets/0x28595150c2e47d8291d994883fac8fe501efd3d8/) | Swing | $599,840 | 21.8% | 0.0 | n/a | 0.8 (low) | 20/63 |
| 4 | [`0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315`](https://copy.tgharbor.fyi/wallets/0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315/) | Intraday | $594,149 | 10.8% | 97.0 | n/a | 2.3 (low) | 4/63 |
| 5 | [`0x416bf0c000935bfeb47348ed0e697098c9376730`](https://copy.tgharbor.fyi/wallets/0x416bf0c000935bfeb47348ed0e697098c9376730/) † | Intraday | $407,552 | 18.5% | 99.7 | n/a | 19.0 (high) | 1/63 |
| 6 | [`0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783`](https://copy.tgharbor.fyi/wallets/0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783/) | Intraday | $198,721 | 27.2% | 26.3 | n/a | 6.6 (moderate) | 9/63 |
| 7 | [`0x5099c7fba238d1cdf2c02693a079c5d2059b6479`](https://copy.tgharbor.fyi/wallets/0x5099c7fba238d1cdf2c02693a079c5d2059b6479/) † | Intraday | $132,804 | 33.9% | 24.8 | n/a | 8.0 (moderate) | 1/63 |
| 8 | [`0xf3541e18b5660c9dc4906a5cd396ef1dc9295105`](https://copy.tgharbor.fyi/wallets/0xf3541e18b5660c9dc4906a5cd396ef1dc9295105/) † | Intraday | $126,801 | 33.1% | 82.7 | n/a | 8.5 (moderate) | 22/63 |
| 9 | [`0x57125d9f4bf7cf4a6400b62b236b1e6f0995d220`](https://copy.tgharbor.fyi/wallets/0x57125d9f4bf7cf4a6400b62b236b1e6f0995d220/) | Intraday | $84,923 | 29.0% | 6.3 | n/a | 3.1 (low) | 2/63 |
| 10 | [`0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f`](https://copy.tgharbor.fyi/wallets/0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f/) † | Intraday | $83,361 | 33.1% | 0.0 | n/a | 1.7 (low) | 8/63 |
| 11 | [`0x4494157045051687b7078a18206b43ca399dd040`](https://copy.tgharbor.fyi/wallets/0x4494157045051687b7078a18206b43ca399dd040/) | Intraday | $68,751 | 31.5% | 3.0 | n/a | 3.8 (low) | 24/63 |
| 12 | [`0x36f5e448c9cf0032551e58919cf4eabefcd742c1`](https://copy.tgharbor.fyi/wallets/0x36f5e448c9cf0032551e58919cf4eabefcd742c1/) † | Intraday | $48,605 | 33.7% | 19.3 | n/a | 0.3 (low) | 5/63 |
| 13 | [`0xb49b7711955d872115e96b8413490f6757867a9f`](https://copy.tgharbor.fyi/wallets/0xb49b7711955d872115e96b8413490f6757867a9f/) | Intraday | $32,150 | 30.4% | 0.0 | n/a | 5.2 (moderate) | 5/63 |
| 14 | [`0x85f4c4c7a0584b7a654e4aeb008ee9efad85fa73`](https://copy.tgharbor.fyi/wallets/0x85f4c4c7a0584b7a654e4aeb008ee9efad85fa73/) | Swing | $30,469 | 13.3% | 0.0 | n/a | 5.1 (moderate) | 10/63 |
| 15 | [`0xa249e2eaa1d40081700c87809fda89fd64ebb605`](https://copy.tgharbor.fyi/wallets/0xa249e2eaa1d40081700c87809fda89fd64ebb605/) | Swing | $30,222 | 22.2% | 5.7 | n/a | 4.6 (low) | 28/63 |
| 16 | [`0x9cfd5c45334201f50156a923c93a4a64a857b19b`](https://copy.tgharbor.fyi/wallets/0x9cfd5c45334201f50156a923c93a4a64a857b19b/) | Swing | $30,141 | 16.8% | 0.0 | n/a | 1.6 (low) | 14/63 |
| 17 | [`0x403d3b21ba8bef93b93460d7ac778c4cce52bc16`](https://copy.tgharbor.fyi/wallets/0x403d3b21ba8bef93b93460d7ac778c4cce52bc16/) | Swing | $27,530 | 23.6% | 22.4 | n/a | 7.5 (moderate) | 8/63 |
| 18 | [`0xc45966de84b39355a3714f5511198789d8c2dfbe`](https://copy.tgharbor.fyi/wallets/0xc45966de84b39355a3714f5511198789d8c2dfbe/) | Intraday | $23,735 | 35.0% | 0.0 | n/a | 6.3 (moderate) | 3/63 |
| 19 | [`0xd384ddec47fed92970ba3e18675202318ac22d1f`](https://copy.tgharbor.fyi/wallets/0xd384ddec47fed92970ba3e18675202318ac22d1f/) | Swing | $23,310 | 14.2% | 0.0 | n/a | 10.5 (moderate) | 19/63 |
| 20 | [`0x1cd311fc0d45fa4952e52d0d3db929443f0e0808`](https://copy.tgharbor.fyi/wallets/0x1cd311fc0d45fa4952e52d0d3db929443f0e0808/) | Swing | $20,127 | 13.1% | 0.0 | n/a | 5.4 (moderate) | 30/63 |
| 21 | [`0x2409b56bc79c86c494152ecf67cc3a7024cbef87`](https://copy.tgharbor.fyi/wallets/0x2409b56bc79c86c494152ecf67cc3a7024cbef87/) † | Intraday | $19,352 | 26.5% | 33.9 | n/a | 7.3 (moderate) | 31/63 |
| 22 | [`0xf33364a83b6002d5070ec5fa31f5d9eb93572732`](https://copy.tgharbor.fyi/wallets/0xf33364a83b6002d5070ec5fa31f5d9eb93572732/) | Intraday | $18,768 | 21.8% | 41.7 | n/a | 5.0 (low) | 10/63 |
| 23 | [`0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a`](https://copy.tgharbor.fyi/wallets/0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a/) | Intraday | $14,923 | 24.5% | 53.6 | n/a | 12.3 (moderate) | 33/63 |
| 24 | [`0x8184e8a5cfac0a0783e389b550f84a0a8bd1b567`](https://copy.tgharbor.fyi/wallets/0x8184e8a5cfac0a0783e389b550f84a0a8bd1b567/) † | Swing | $11,324 | 24.8% | 0.0 | n/a | 2.0 (low) | 29/63 |
| 25 | [`0xa3b04fafea87415ef93de279d5bc3a7a190064d9`](https://copy.tgharbor.fyi/wallets/0xa3b04fafea87415ef93de279d5bc3a7a190064d9/) | Swing | $10,853 | 22.0% | 0.0 | n/a | 7.2 (moderate) | 9/63 |

† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. `ineligible_reason` in `data/wallets.json` says why.

### Copy Cost & 63-Day Track Record

- **Copy cost** is the estimated fee for mirroring every trade in proportion, in basis points of equity per day: `turnover_30d × 7.5 / 30`. The 7.5 bps are the 4.5 bps Hyperliquid taker fee plus the 3 bps builder fee. Low is ≤ 5, moderate ≤ 15 and high > 15. Slippage and funding come on top.
- **Days in list** counts on how many of the 63 daily lists kept by CopyHarbor the wallet was tracked, as copyable or as filtered. It says how long the wallet has been observed, not how well it traded.

Each address links to the wallet report with these figures. To set up a copy, open `https://copy.tgharbor.fyi/app/?wallets=<address>`, for example [with one wallet from this table](https://copy.tgharbor.fyi/app/?wallets=0x803d77ff0fc1a2be003e74e04b6bec99dc8178f0).

## Filtered Uncopyable / HFT Wallets

These wallets make money, but a follower would struggle to get the same trades at similar prices.

| Address | Reason | 30d PnL | Fills/day | Median Hold | Turnover |
| --- | --- | ---: | ---: | ---: | ---: |
| [`0xda3768e9299e1fd81708ec030dac5ea37125f7b5`](https://copy.tgharbor.fyi/wallets/0xda3768e9299e1fd81708ec030dac5ea37125f7b5/) | High-frequency / scalper: 225.7 fills/day (filter: 100 or more) | $4,316,019 | 225.7 | 5.9 h | 10.0x |
| [`0xb7124430f4d51d93f038ac793faa46767403bc5c`](https://copy.tgharbor.fyi/wallets/0xb7124430f4d51d93f038ac793faa46767403bc5c/) | High-frequency / scalper: 414.3 fills/day (filter: 100 or more) | $223,199 | 414.3 | 49.3 min | 17.2x |
| [`0x9b3462590c000fd968ed972cc78de2b035c4fd3c`](https://copy.tgharbor.fyi/wallets/0x9b3462590c000fd968ed972cc78de2b035c4fd3c/) | High-frequency / scalper: 392.0 fills/day (filter: 100 or more) | $144,793 | 392.0 | n/a | 15.9x |
| [`0x591dc00caa73658b99cbd5398484cf5e833dc3d5`](https://copy.tgharbor.fyi/wallets/0x591dc00caa73658b99cbd5398484cf5e833dc3d5/) | Short holding time: median hold 1.0m (filter: under 30m) | $140,500 | 85.6 | 1 min | 18.2x |
| [`0x5db839eb1bb04158e3029ccad438edc90542f5d0`](https://copy.tgharbor.fyi/wallets/0x5db839eb1bb04158e3029ccad438edc90542f5d0/) | High turnover: 30-day volume 203.0x account value (filter: over 120x) | $108,192 | 29.9 | 3.7 h | 203.0x |
| [`0x1eade926f85b910cc558c6f014ca65bf7f0f9f72`](https://copy.tgharbor.fyi/wallets/0x1eade926f85b910cc558c6f014ca65bf7f0f9f72/) | High-frequency / scalper: 390.5 fills/day (filter: 100 or more) | $94,523 | 390.5 | 21.6 h | 15.4x |
| [`0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed`](https://copy.tgharbor.fyi/wallets/0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed/) | High-frequency / scalper: 108.3 fills/day (filter: 100 or more) | $92,668 | 108.3 | 2.6 h | 24.9x |
| [`0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b`](https://copy.tgharbor.fyi/wallets/0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b/) | High-frequency / scalper: 246.7 fills/day (filter: 100 or more) | $79,933 | 246.7 | 4.6 h | 80.3x |
| [`0xf9e34df9b8d00d37cf3826d0255f124165b2e318`](https://copy.tgharbor.fyi/wallets/0xf9e34df9b8d00d37cf3826d0255f124165b2e318/) | High turnover: 30-day volume 158.0x account value (filter: over 120x) | $66,419 | 0.0 | n/a | 158.0x |
| [`0x323f5af42fad4f877e84488b39443f42b964b88d`](https://copy.tgharbor.fyi/wallets/0x323f5af42fad4f877e84488b39443f42b964b88d/) | High turnover: 30-day volume 169.5x account value (filter: over 120x) | $61,657 | 99.9 | 9.5 h | 169.5x |
| [`0xd74da9d828888f0b128c292b0ad5a5aca43e5e32`](https://copy.tgharbor.fyi/wallets/0xd74da9d828888f0b128c292b0ad5a5aca43e5e32/) | High-frequency / scalper: 191.7 fills/day (filter: 100 or more) | $59,954 | 191.7 | n/a | 64.1x |
| [`0x79bf38b6364457a32be11763ca3c8c2a658ff829`](https://copy.tgharbor.fyi/wallets/0x79bf38b6364457a32be11763ca3c8c2a658ff829/) | High-frequency / scalper: 334.0 fills/day (filter: 100 or more) | $48,245 | 334.0 | 19.0 h | 6.5x |
| [`0x487c7898c8c8362cf709fd468090a457a5b7b808`](https://copy.tgharbor.fyi/wallets/0x487c7898c8c8362cf709fd468090a457a5b7b808/) | High-frequency / scalper: 142.0 fills/day (filter: 100 or more) | $33,512 | 142.0 | 23.6 h | 7.0x |
| [`0xd0b1b1b4f84951d9495274cfc23a0970a74371af`](https://copy.tgharbor.fyi/wallets/0xd0b1b1b4f84951d9495274cfc23a0970a74371af/) | High-frequency / scalper: 351.6 fills/day (filter: 100 or more) | $27,343 | 351.6 | n/a | 14.4x |
| [`0x1fd88144411556d2dbc756a75f3e87e3b4c3c629`](https://copy.tgharbor.fyi/wallets/0x1fd88144411556d2dbc756a75f3e87e3b4c3c629/) | High-frequency / scalper: 121.2 fills/day (filter: 100 or more), median hold 4.9m (filter: under 30m) | $23,341 | 121.2 | 4.9 min | 8.8x |
| [`0x660e0670d461913ccea270fd357ce1f8bd656290`](https://copy.tgharbor.fyi/wallets/0x660e0670d461913ccea270fd357ce1f8bd656290/) | High-frequency / scalper: 449.6 fills/day (filter: 100 or more), median hold 10.9m (filter: under 30m), 30-day volume 189.0x account value (filter: over 120x) | $21,061 | 449.6 | 10.9 min | 189.0x |
| [`0x723fe6e68bced0a7029d336ba84d5e08080fd5d9`](https://copy.tgharbor.fyi/wallets/0x723fe6e68bced0a7029d336ba84d5e08080fd5d9/) | Short holding time: median hold 1.0m (filter: under 30m) | $19,431 | 92.1 | 1 min | 42.1x |
| [`0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1`](https://copy.tgharbor.fyi/wallets/0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1/) | High-frequency / scalper: 387.7 fills/day (filter: 100 or more) | $18,120 | 387.7 | n/a | 2.5x |
| [`0x4675a6d0920adb300242db2d3de125623d0e5ec5`](https://copy.tgharbor.fyi/wallets/0x4675a6d0920adb300242db2d3de125623d0e5ec5/) | High-frequency / scalper: 109.4 fills/day (filter: 100 or more), 30-day volume 253.0x account value (filter: over 120x) | $16,168 | 109.4 | n/a | 253.0x |
| [`0x91344baffce7b403d57a6d7260f500a4d501f73b`](https://copy.tgharbor.fyi/wallets/0x91344baffce7b403d57a6d7260f500a4d501f73b/) | High-frequency / scalper: 436.9 fills/day (filter: 100 or more), median hold 0.9m (filter: under 30m) | $15,964 | 436.9 | 0.9 min | 20.8x |
| [`0x5ab8f4c10464d226f7cca2213302c7aadce455ef`](https://copy.tgharbor.fyi/wallets/0x5ab8f4c10464d226f7cca2213302c7aadce455ef/) | High-frequency / scalper: 289.3 fills/day (filter: 100 or more), 30-day volume 135.9x account value (filter: over 120x) | $13,815 | 289.3 | 1.5 h | 135.9x |
| [`0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb`](https://copy.tgharbor.fyi/wallets/0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb/) | High-frequency / scalper: 109.1 fills/day (filter: 100 or more), median hold 0.2m (filter: under 30m) | $11,957 | 109.1 | 0.2 min | 28.2x |
| [`0xae8022eb8574711c09e266ff739092e58b98d5c1`](https://copy.tgharbor.fyi/wallets/0xae8022eb8574711c09e266ff739092e58b98d5c1/) | Short holding time: median hold 0.0m (filter: under 30m) | $9,951 | 26.6 | 0 min | 17.1x |
| [`0x51a3ae53b422b6bf23393fa4c73081bd25d7f591`](https://copy.tgharbor.fyi/wallets/0x51a3ae53b422b6bf23393fa4c73081bd25d7f591/) | High-frequency / scalper: 475.6 fills/day (filter: 100 or more) | $7,004 | 475.6 | 1.4 h | 68.2x |
| [`0xe2fd082c60f82799803ef5e6095e46f4c57ee184`](https://copy.tgharbor.fyi/wallets/0xe2fd082c60f82799803ef5e6095e46f4c57ee184/) | High-frequency / scalper: 318.4 fills/day (filter: 100 or more), median hold 9.3m (filter: under 30m) | $3,693 | 318.4 | 9.3 min | 30.9x |
| [`0x95dc4220b6e8be23079e55f7809ac60f514f9a0c`](https://copy.tgharbor.fyi/wallets/0x95dc4220b6e8be23079e55f7809ac60f514f9a0c/) | High-frequency / scalper: 141.1 fills/day (filter: 100 or more) | $2,088 | 141.1 | n/a | 44.4x |
| [`0xea0594728a9de43d8c48a88e92d981ee0c375032`](https://copy.tgharbor.fyi/wallets/0xea0594728a9de43d8c48a88e92d981ee0c375032/) | High-frequency / scalper: 218.0 fills/day (filter: 100 or more) | $2,021 | 218.0 | 9.7 h | 43.4x |
| [`0x0b1c3722b601d811edc9fff00320a33cb78d83f0`](https://copy.tgharbor.fyi/wallets/0x0b1c3722b601d811edc9fff00320a33cb78d83f0/) | High-frequency / scalper: 223.1 fills/day (filter: 100 or more) | $1,051 | 223.1 | 3.1 h | 51.2x |
| [`0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245`](https://copy.tgharbor.fyi/wallets/0x2d143e6b43c030b7a4c35eec667bbb3c16dc7245/) | High-frequency / scalper: 223.3 fills/day (filter: 100 or more) | $218 | 223.3 | 55.6 min | 53.9x |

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
- **A missing value does not fail a rule, except for the account value.** 30 of the 33 copyable wallets here have no measured median hold. They passed on the other rules only.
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
