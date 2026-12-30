# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied fill.

This repository is a daily snapshot of the wallets behind that leaderboard: the ones that trade slowly enough to be copied, and the ones filtered out because they trade too fast, turn over too much or have no capital.

**Snapshot date: 2026-12-30 — 63 tracked wallets: 33 copyable (13 Swing, 20 Intraday), 30 filtered (47.6%): 30 HFT/Scalp/Turnover, 0 no capital.**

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
| 1 | [`0x803d77ff0fc1a2be003e74e04b6bec99dc8178f0`](https://copy.tgharbor.fyi/wallets/0x803d77ff0fc1a2be003e74e04b6bec99dc8178f0/) | Intraday | $2,274,192 | 34.7% | 70.5 | n/a | 0.2 (low) | 1/62 |
| 2 | [`0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315`](https://copy.tgharbor.fyi/wallets/0x169ba96d963e77a87dbe58922ecdcdd0f0cf3315/) | Intraday | $601,329 | 9.6% | 72.9 | n/a | 2.2 (low) | 3/62 |
| 3 | [`0x28595150c2e47d8291d994883fac8fe501efd3d8`](https://copy.tgharbor.fyi/wallets/0x28595150c2e47d8291d994883fac8fe501efd3d8/) | Swing | $494,713 | 16.5% | 0.0 | n/a | 0.7 (low) | 19/62 |
| 4 | [`0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783`](https://copy.tgharbor.fyi/wallets/0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783/) | Intraday | $311,211 | 27.2% | 56.8 | n/a | 6.6 (moderate) | 8/62 |
| 5 | [`0x6041f881358c71d64bc9253c9ba0391df69f7d98`](https://copy.tgharbor.fyi/wallets/0x6041f881358c71d64bc9253c9ba0391df69f7d98/) | Swing | $174,749 | 19.7% | 0.0 | n/a | 0.3 (low) | 16/62 |
| 6 | [`0x591dc00caa73658b99cbd5398484cf5e833dc3d5`](https://copy.tgharbor.fyi/wallets/0x591dc00caa73658b99cbd5398484cf5e833dc3d5/) | Swing | $170,198 | 9.9% | 24.1 | n/a | 3.8 (low) | 19/62 |
| 7 | [`0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed`](https://copy.tgharbor.fyi/wallets/0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed/) | Intraday | $147,735 | 31.9% | 33.9 | 8.0 h | 6.1 (moderate) | 13/62 |
| 8 | [`0x36f5e448c9cf0032551e58919cf4eabefcd742c1`](https://copy.tgharbor.fyi/wallets/0x36f5e448c9cf0032551e58919cf4eabefcd742c1/) † | Intraday | $75,747 | 33.7% | 13.4 | 33.5 h | 0.3 (low) | 4/62 |
| 9 | [`0x4494157045051687b7078a18206b43ca399dd040`](https://copy.tgharbor.fyi/wallets/0x4494157045051687b7078a18206b43ca399dd040/) | Intraday | $65,297 | 31.3% | 7.6 | n/a | 3.9 (low) | 23/62 |
| 10 | [`0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f`](https://copy.tgharbor.fyi/wallets/0xb604a7e8a816c0cafa0f96a3011c3e0a78d2144f/) † | Intraday | $64,714 | 33.1% | 34.0 | 6.9 h | 1.9 (low) | 7/62 |
| 11 | [`0xd384ddec47fed92970ba3e18675202318ac22d1f`](https://copy.tgharbor.fyi/wallets/0xd384ddec47fed92970ba3e18675202318ac22d1f/) | Intraday | $59,009 | 14.0% | 2.1 | n/a | 19.4 (high) | 18/62 |
| 12 | [`0x7d65d2077aea0cff472d40b9ebd759c39baafc33`](https://copy.tgharbor.fyi/wallets/0x7d65d2077aea0cff472d40b9ebd759c39baafc33/) | Intraday | $38,918 | 32.1% | 23.2 | 36.8 h | 4.6 (low) | 2/62 |
| 13 | [`0xb49b7711955d872115e96b8413490f6757867a9f`](https://copy.tgharbor.fyi/wallets/0xb49b7711955d872115e96b8413490f6757867a9f/) | Intraday | $36,418 | 30.4% | 36.6 | n/a | 5.1 (moderate) | 4/62 |
| 14 | [`0xa249e2eaa1d40081700c87809fda89fd64ebb605`](https://copy.tgharbor.fyi/wallets/0xa249e2eaa1d40081700c87809fda89fd64ebb605/) | Swing | $31,470 | 20.2% | 3.0 | n/a | 4.8 (low) | 27/62 |
| 15 | [`0x9cfd5c45334201f50156a923c93a4a64a857b19b`](https://copy.tgharbor.fyi/wallets/0x9cfd5c45334201f50156a923c93a4a64a857b19b/) | Swing | $30,141 | 16.8% | 1.4 | n/a | 1.6 (low) | 13/62 |
| 16 | [`0x2409b56bc79c86c494152ecf67cc3a7024cbef87`](https://copy.tgharbor.fyi/wallets/0x2409b56bc79c86c494152ecf67cc3a7024cbef87/) † | Intraday | $25,515 | 30.4% | 58.8 | n/a | 7.6 (moderate) | 30/62 |
| 17 | [`0xc45966de84b39355a3714f5511198789d8c2dfbe`](https://copy.tgharbor.fyi/wallets/0xc45966de84b39355a3714f5511198789d8c2dfbe/) | Intraday | $25,493 | 35.0% | 44.1 | 5.2 h | 6.3 (moderate) | 2/62 |
| 18 | [`0x8184e8a5cfac0a0783e389b550f84a0a8bd1b567`](https://copy.tgharbor.fyi/wallets/0x8184e8a5cfac0a0783e389b550f84a0a8bd1b567/) † | Swing | $19,613 | 24.8% | 0.0 | n/a | 2.2 (low) | 28/62 |
| 19 | [`0xf33364a83b6002d5070ec5fa31f5d9eb93572732`](https://copy.tgharbor.fyi/wallets/0xf33364a83b6002d5070ec5fa31f5d9eb93572732/) | Swing | $18,890 | 21.8% | 1.6 | n/a | 5.1 (moderate) | 9/62 |
| 20 | [`0x1fd88144411556d2dbc756a75f3e87e3b4c3c629`](https://copy.tgharbor.fyi/wallets/0x1fd88144411556d2dbc756a75f3e87e3b4c3c629/) | Swing | $18,872 | 6.0% | 17.0 | n/a | 1.8 (low) | 8/62 |
| 21 | [`0xef2ac5c3952a6917396e3a63eac93f4e2c692b42`](https://copy.tgharbor.fyi/wallets/0xef2ac5c3952a6917396e3a63eac93f4e2c692b42/) | Intraday | $17,281 | 32.1% | 0.0 | n/a | 11.4 (moderate) | 8/62 |
| 22 | [`0x564bbf08f4c190e12fb8317776925120c8305296`](https://copy.tgharbor.fyi/wallets/0x564bbf08f4c190e12fb8317776925120c8305296/) † | Swing | $16,361 | 14.5% | 9.1 | n/a | 1.3 (low) | 2/62 |
| 23 | [`0xe72c907c89a989a65e369f8c57b24516ef6040c6`](https://copy.tgharbor.fyi/wallets/0xe72c907c89a989a65e369f8c57b24516ef6040c6/) † | Swing | $15,958 | 14.1% | 22.1 | 6.5 h | 11.1 (moderate) | 3/62 |
| 24 | [`0x27a3144d9d1acdec3b6bcef17693f7bdbc3d044b`](https://copy.tgharbor.fyi/wallets/0x27a3144d9d1acdec3b6bcef17693f7bdbc3d044b/) † | Intraday | $11,109 | 21.4% | 55.8 | n/a | 1.9 (low) | 13/62 |
| 25 | [`0xe84dcc9febd47c41583a7274ebbc06f2f0b12bb6`](https://copy.tgharbor.fyi/wallets/0xe84dcc9febd47c41583a7274ebbc06f2f0b12bb6/) † | Intraday | $11,045 | 32.1% | 70.5 | n/a | 1.5 (low) | 59/62 |

† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. `ineligible_reason` in `data/wallets.json` says why.

### Copy Cost & 62-Day Track Record

- **Copy cost** is the estimated fee for mirroring every trade in proportion, in basis points of equity per day: `turnover_30d × 7.5 / 30`. The 7.5 bps are the 4.5 bps Hyperliquid taker fee plus the 3 bps builder fee. Low is ≤ 5, moderate ≤ 15 and high > 15. Slippage and funding come on top.
- **Days in list** counts on how many of the 62 daily lists kept by CopyHarbor the wallet was tracked, as copyable or as filtered. It says how long the wallet has been observed, not how well it traded.

Each address links to the wallet report with these figures. To set up a copy, open `https://copy.tgharbor.fyi/app/?wallets=<address>`, for example [with one wallet from this table](https://copy.tgharbor.fyi/app/?wallets=0x803d77ff0fc1a2be003e74e04b6bec99dc8178f0).

## Filtered Uncopyable / HFT Wallets

These wallets make money, but a follower would struggle to get the same trades at similar prices.

| Address | Reason | 30d PnL | Fills/day | Median Hold | Turnover |
| --- | --- | ---: | ---: | ---: | ---: |
| [`0x1116b5fcc070945062e8879841c29807db373d0d`](https://copy.tgharbor.fyi/wallets/0x1116b5fcc070945062e8879841c29807db373d0d/) | High-frequency / scalper: 319.0 fills/day (filter: 100 or more) | $1,567,636 | 319.0 | n/a | 56.9x |
| [`0x000461a73d3985eef4923655782aa5d0de75c111`](https://copy.tgharbor.fyi/wallets/0x000461a73d3985eef4923655782aa5d0de75c111/) | High-frequency / scalper: 435.3 fills/day (filter: 100 or more) | $616,521 | 435.3 | 5.6 h | 16.5x |
| [`0xba4a366fb9fe27eb74d1c71500380589fa89aa5d`](https://copy.tgharbor.fyi/wallets/0xba4a366fb9fe27eb74d1c71500380589fa89aa5d/) | High turnover: 30-day volume 181.3x account value (filter: over 120x) | $437,695 | 0.0 | n/a | 181.3x |
| [`0x5db839eb1bb04158e3029ccad438edc90542f5d0`](https://copy.tgharbor.fyi/wallets/0x5db839eb1bb04158e3029ccad438edc90542f5d0/) | High turnover: 30-day volume 204.1x account value (filter: over 120x) | $118,295 | 31.4 | 3.7 h | 204.1x |
| [`0xf3541e18b5660c9dc4906a5cd396ef1dc9295105`](https://copy.tgharbor.fyi/wallets/0xf3541e18b5660c9dc4906a5cd396ef1dc9295105/) | High-frequency / scalper: 344.4 fills/day (filter: 100 or more) | $99,795 | 344.4 | 17.4 h | 35.8x |
| [`0x08a57ec956999eda3641ef64e513bf18899d3102`](https://copy.tgharbor.fyi/wallets/0x08a57ec956999eda3641ef64e513bf18899d3102/) | Short holding time: median hold 0.3m (filter: under 30m) | $95,017 | 29.2 | 0.3 min | 51.6x |
| [`0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b`](https://copy.tgharbor.fyi/wallets/0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b/) | High-frequency / scalper: 167.8 fills/day (filter: 100 or more) | $94,230 | 167.8 | 2.6 h | 89.1x |
| [`0x323f5af42fad4f877e84488b39443f42b964b88d`](https://copy.tgharbor.fyi/wallets/0x323f5af42fad4f877e84488b39443f42b964b88d/) | High turnover: 30-day volume 154.6x account value (filter: over 120x) | $81,926 | 87.6 | 12.8 h | 154.6x |
| [`0xf9e34df9b8d00d37cf3826d0255f124165b2e318`](https://copy.tgharbor.fyi/wallets/0xf9e34df9b8d00d37cf3826d0255f124165b2e318/) | High turnover: 30-day volume 154.8x account value (filter: over 120x) | $67,023 | 0.0 | n/a | 154.8x |
| [`0x3923ef072f51e306f8c9b9e91adb7bc920da0dab`](https://copy.tgharbor.fyi/wallets/0x3923ef072f51e306f8c9b9e91adb7bc920da0dab/) | High-frequency / scalper: 188.3 fills/day (filter: 100 or more) | $34,949 | 188.3 | 4.4 h | 80.9x |
| [`0x487c7898c8c8362cf709fd468090a457a5b7b808`](https://copy.tgharbor.fyi/wallets/0x487c7898c8c8362cf709fd468090a457a5b7b808/) | High-frequency / scalper: 246.1 fills/day (filter: 100 or more) | $34,857 | 246.1 | 24.4 h | 6.8x |
| [`0xa032b3cd56e42d1484a88b25828c89eb2f037703`](https://copy.tgharbor.fyi/wallets/0xa032b3cd56e42d1484a88b25828c89eb2f037703/) | High-frequency / scalper: 126.4 fills/day (filter: 100 or more), 30-day volume 188.6x account value (filter: over 120x) | $34,762 | 126.4 | n/a | 188.6x |
| [`0x403d3b21ba8bef93b93460d7ac778c4cce52bc16`](https://copy.tgharbor.fyi/wallets/0x403d3b21ba8bef93b93460d7ac778c4cce52bc16/) | High-frequency / scalper: 149.0 fills/day (filter: 100 or more) | $34,240 | 149.0 | 3.5 h | 31.9x |
| [`0x79bf38b6364457a32be11763ca3c8c2a658ff829`](https://copy.tgharbor.fyi/wallets/0x79bf38b6364457a32be11763ca3c8c2a658ff829/) | High-frequency / scalper: 118.4 fills/day (filter: 100 or more) | $28,849 | 118.4 | 17.1 h | 5.0x |
| [`0x1cd311fc0d45fa4952e52d0d3db929443f0e0808`](https://copy.tgharbor.fyi/wallets/0x1cd311fc0d45fa4952e52d0d3db929443f0e0808/) | High-frequency / scalper: 117.0 fills/day (filter: 100 or more) | $24,402 | 117.0 | 40.1 min | 25.0x |
| [`0x660e0670d461913ccea270fd357ce1f8bd656290`](https://copy.tgharbor.fyi/wallets/0x660e0670d461913ccea270fd357ce1f8bd656290/) | High-frequency / scalper: 282.3 fills/day (filter: 100 or more), median hold 9.4m (filter: under 30m), 30-day volume 193.8x account value (filter: over 120x) | $24,048 | 282.3 | 9.4 min | 193.8x |
| [`0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1`](https://copy.tgharbor.fyi/wallets/0xc4af0bed6e88d2d469c5566128a867aedcdcc4f1/) | High-frequency / scalper: 226.5 fills/day (filter: 100 or more) | $22,036 | 226.5 | n/a | 2.5x |
| [`0x4675a6d0920adb300242db2d3de125623d0e5ec5`](https://copy.tgharbor.fyi/wallets/0x4675a6d0920adb300242db2d3de125623d0e5ec5/) | High-frequency / scalper: 355.0 fills/day (filter: 100 or more), 30-day volume 268.9x account value (filter: over 120x) | $20,106 | 355.0 | n/a | 268.9x |
| [`0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a`](https://copy.tgharbor.fyi/wallets/0x4a0b172b1f5bb70746c01583abcf2cb915e6e13a/) | High-frequency / scalper: 167.0 fills/day (filter: 100 or more) | $14,358 | 167.0 | 8.2 h | 50.1x |
| [`0x5ab8f4c10464d226f7cca2213302c7aadce455ef`](https://copy.tgharbor.fyi/wallets/0x5ab8f4c10464d226f7cca2213302c7aadce455ef/) | High-frequency / scalper: 258.9 fills/day (filter: 100 or more), 30-day volume 138.7x account value (filter: over 120x) | $13,575 | 258.9 | 13.5 h | 138.7x |
| [`0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb`](https://copy.tgharbor.fyi/wallets/0x82f085a87d4b41f4f8dd3073ed67d8e5ad52dfeb/) | Short holding time: median hold 1.0m (filter: under 30m) | $11,706 | 5.2 | 1 min | 27.2x |
| [`0xae8022eb8574711c09e266ff739092e58b98d5c1`](https://copy.tgharbor.fyi/wallets/0xae8022eb8574711c09e266ff739092e58b98d5c1/) | Short holding time: median hold 0.0m (filter: under 30m) | $9,579 | 9.7 | 0 min | 17.0x |
| [`0xef3d048fc644f8cce5f1b46aee95c0f8987d02a7`](https://copy.tgharbor.fyi/wallets/0xef3d048fc644f8cce5f1b46aee95c0f8987d02a7/) | High-frequency / scalper: 268.8 fills/day (filter: 100 or more), median hold 0.7m (filter: under 30m) | $8,736 | 268.8 | 0.7 min | 9.5x |
| [`0xa582c011842e4aa4d3e3578128dd9851c5846a5c`](https://copy.tgharbor.fyi/wallets/0xa582c011842e4aa4d3e3578128dd9851c5846a5c/) | Short holding time: median hold 18.8m (filter: under 30m) | $8,594 | 69.9 | 18.8 min | 20.1x |
| [`0x723fe6e68bced0a7029d336ba84d5e08080fd5d9`](https://copy.tgharbor.fyi/wallets/0x723fe6e68bced0a7029d336ba84d5e08080fd5d9/) | High-frequency / scalper: 101.4 fills/day (filter: 100 or more), median hold 1.0m (filter: under 30m) | $7,974 | 101.4 | 1 min | 44.2x |
| [`0xec9748bfa24a408e05705e4cf5290076c4a7e270`](https://copy.tgharbor.fyi/wallets/0xec9748bfa24a408e05705e4cf5290076c4a7e270/) | High-frequency / scalper: 243.2 fills/day (filter: 100 or more) | $6,954 | 243.2 | 55.6 min | 74.0x |
| [`0x16f1195cae5d500c7d8f419e3b15185a14470cbf`](https://copy.tgharbor.fyi/wallets/0x16f1195cae5d500c7d8f419e3b15185a14470cbf/) | High-frequency / scalper: 420.6 fills/day (filter: 100 or more) | $5,307 | 420.6 | 33 min | 45.2x |
| [`0x95dc4220b6e8be23079e55f7809ac60f514f9a0c`](https://copy.tgharbor.fyi/wallets/0x95dc4220b6e8be23079e55f7809ac60f514f9a0c/) | High-frequency / scalper: 327.9 fills/day (filter: 100 or more), median hold 5.5m (filter: under 30m) | $2,112 | 327.9 | 5.5 min | 44.5x |
| [`0x0b1c3722b601d811edc9fff00320a33cb78d83f0`](https://copy.tgharbor.fyi/wallets/0x0b1c3722b601d811edc9fff00320a33cb78d83f0/) | High-frequency / scalper: 126.7 fills/day (filter: 100 or more) | $1,552 | 126.7 | 6.3 h | 48.6x |
| [`0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf`](https://copy.tgharbor.fyi/wallets/0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf/) | High turnover: 30-day volume 204.8x account value (filter: over 120x) | $0 | 0.0 | n/a | 204.8x |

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
- **A missing value does not fail a rule, except for the account value.** 25 of the 33 copyable wallets here have no measured median hold. They passed on the other rules only.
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
