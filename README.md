# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied fill.

This repository is a daily snapshot of the wallets behind that leaderboard: the ones slow enough to follow, and the profitable ones that are too fast.

**Snapshot date: 2026-12-27 — 81 tracked wallets: 60 copyable (27 Swing, 33 Intraday), 21 filtered HFT/Scalp/Turnover (25.9%).**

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

| Rank | Address | Style | 30d PnL | Max DD | Fills/day | Median Hold |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 1 | [`0x1116b5fcc070945062e8879841c29807db373d0d`](https://copy.tgharbor.fyi/wallets/0x1116b5fcc070945062e8879841c29807db373d0d/) † | Intraday | $1,568,402 | 21.6% | 0.0 | n/a |
| 2 | [`0x6fadc31ce2fd163b1aeecbd43ef1293e5150430d`](https://copy.tgharbor.fyi/wallets/0x6fadc31ce2fd163b1aeecbd43ef1293e5150430d/) † | Intraday | $1,201,205 | 11.6% | 0.0 | n/a |
| 3 | [`0x28595150c2e47d8291d994883fac8fe501efd3d8`](https://copy.tgharbor.fyi/wallets/0x28595150c2e47d8291d994883fac8fe501efd3d8/) | Swing | $498,188 | 8.8% | 0.0 | n/a |
| 4 | [`0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548`](https://copy.tgharbor.fyi/wallets/0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548/) | Swing | $421,313 | 12.8% | 0.0 | n/a |
| 5 | [`0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783`](https://copy.tgharbor.fyi/wallets/0x9c68cd0568eb47bad36ecd8090e6c1d1396a7783/) | Swing | $419,541 | 22.3% | 0.0 | n/a |
| 6 | [`0xefba0f56eef05f6a7d614ce519d2e284b46d3583`](https://copy.tgharbor.fyi/wallets/0xefba0f56eef05f6a7d614ce519d2e284b46d3583/) † | Swing | $196,977 | 12.9% | 0.0 | n/a |
| 7 | [`0x591dc00caa73658b99cbd5398484cf5e833dc3d5`](https://copy.tgharbor.fyi/wallets/0x591dc00caa73658b99cbd5398484cf5e833dc3d5/) | Intraday | $161,592 | 12.5% | 54.9 | n/a |
| 8 | [`0x025c62433ecf89ed45edf7f41bf05318204d0b2b`](https://copy.tgharbor.fyi/wallets/0x025c62433ecf89ed45edf7f41bf05318204d0b2b/) † | Intraday | $149,412 | 24.4% | 51.5 | n/a |
| 9 | [`0x6041f881358c71d64bc9253c9ba0391df69f7d98`](https://copy.tgharbor.fyi/wallets/0x6041f881358c71d64bc9253c9ba0391df69f7d98/) | Swing | $122,536 | 24.0% | 0.0 | n/a |
| 10 | [`0xa7a87bade491b531e6ce031bc8ea4a0b4600f771`](https://copy.tgharbor.fyi/wallets/0xa7a87bade491b531e6ce031bc8ea4a0b4600f771/) † | Swing | $110,438 | 13.4% | 0.0 | n/a |
| 11 | [`0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b`](https://copy.tgharbor.fyi/wallets/0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b/) | Intraday | $96,036 | 24.1% | 21.7 | 28.2 h |
| 12 | [`0x6e9c76b40310cae8c7f9f6b93f33d56a59651ab3`](https://copy.tgharbor.fyi/wallets/0x6e9c76b40310cae8c7f9f6b93f33d56a59651ab3/) | Intraday | $79,528 | 33.8% | 40.5 | n/a |
| 13 | [`0xa8e1f3e89acd77bcbee496e2200412ed3f89b854`](https://copy.tgharbor.fyi/wallets/0xa8e1f3e89acd77bcbee496e2200412ed3f89b854/) | Intraday | $75,974 | 30.0% | 0.0 | n/a |
| 14 | [`0x9e7c76c94eb64683377381a88c597421ff324edf`](https://copy.tgharbor.fyi/wallets/0x9e7c76c94eb64683377381a88c597421ff324edf/) | Swing | $75,753 | 24.4% | 16.0 | n/a |
| 15 | [`0x1eade926f85b910cc558c6f014ca65bf7f0f9f72`](https://copy.tgharbor.fyi/wallets/0x1eade926f85b910cc558c6f014ca65bf7f0f9f72/) | Intraday | $70,294 | 26.2% | 61.3 | n/a |
| 16 | [`0x4494157045051687b7078a18206b43ca399dd040`](https://copy.tgharbor.fyi/wallets/0x4494157045051687b7078a18206b43ca399dd040/) | Intraday | $66,338 | 34.9% | 2.2 | n/a |
| 17 | [`0xd384ddec47fed92970ba3e18675202318ac22d1f`](https://copy.tgharbor.fyi/wallets/0xd384ddec47fed92970ba3e18675202318ac22d1f/) | Intraday | $65,940 | 13.3% | 0.0 | n/a |
| 18 | [`0x403d3b21ba8bef93b93460d7ac778c4cce52bc16`](https://copy.tgharbor.fyi/wallets/0x403d3b21ba8bef93b93460d7ac778c4cce52bc16/) | Intraday | $63,556 | 23.6% | 93.1 | n/a |
| 19 | [`0xad4e801ff1bf05878dc46ba642274734394f67f5`](https://copy.tgharbor.fyi/wallets/0xad4e801ff1bf05878dc46ba642274734394f67f5/) | Intraday | $51,884 | 17.0% | 12.2 | n/a |
| 20 | [`0xdec53aa5b5b6ec2518814061b1ec72f6a26bb5b8`](https://copy.tgharbor.fyi/wallets/0xdec53aa5b5b6ec2518814061b1ec72f6a26bb5b8/) | Swing | $49,503 | 17.7% | 0.0 | n/a |
| 21 | [`0xccb8aae891ef4d158b0fc897e21d067904afb35c`](https://copy.tgharbor.fyi/wallets/0xccb8aae891ef4d158b0fc897e21d067904afb35c/) | Intraday | $45,926 | 31.4% | 0.0 | n/a |
| 22 | [`0x9730d8c06ae2a28bada2ca793f464657e9314833`](https://copy.tgharbor.fyi/wallets/0x9730d8c06ae2a28bada2ca793f464657e9314833/) | Intraday | $43,109 | 34.7% | 5.7 | n/a |
| 23 | [`0xa249e2eaa1d40081700c87809fda89fd64ebb605`](https://copy.tgharbor.fyi/wallets/0xa249e2eaa1d40081700c87809fda89fd64ebb605/) | Swing | $41,560 | 20.1% | 28.4 | n/a |
| 24 | [`0xd74da9d828888f0b128c292b0ad5a5aca43e5e32`](https://copy.tgharbor.fyi/wallets/0xd74da9d828888f0b128c292b0ad5a5aca43e5e32/) | Intraday | $38,177 | 34.0% | 53.6 | n/a |
| 25 | [`0x36f5e448c9cf0032551e58919cf4eabefcd742c1`](https://copy.tgharbor.fyi/wallets/0x36f5e448c9cf0032551e58919cf4eabefcd742c1/) † | Intraday | $36,994 | 26.1% | 16.6 | n/a |

† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. `ineligible_reason` in `data/wallets.json` says why.

## Filtered Uncopyable / HFT Wallets

These wallets make money, but a follower would struggle to get the same trades at similar prices.

| Address | Reason | 30d PnL | Fills/day | Median Hold | Turnover |
| --- | --- | ---: | ---: | ---: | ---: |
| [`0xba4a366fb9fe27eb74d1c71500380589fa89aa5d`](https://copy.tgharbor.fyi/wallets/0xba4a366fb9fe27eb74d1c71500380589fa89aa5d/) | High turnover: 30-day volume 214.2x account value (filter: over 120x) | $648,089 | 48.4 | n/a | 214.2x |
| [`0x000461a73d3985eef4923655782aa5d0de75c111`](https://copy.tgharbor.fyi/wallets/0x000461a73d3985eef4923655782aa5d0de75c111/) | High-frequency / scalper: 164.5 fills/day (filter: 100 or more) | $598,585 | 164.5 | n/a | 15.3x |
| [`0x12f5f5ce07647f5e7bf9ea054ea119d1cbb85a9b`](https://copy.tgharbor.fyi/wallets/0x12f5f5ce07647f5e7bf9ea054ea119d1cbb85a9b/) | High-frequency / scalper: 319.3 fills/day (filter: 100 or more), 30-day volume 198.0x account value (filter: over 120x) | $556,619 | 319.3 | n/a | 198.0x |
| [`0x5db839eb1bb04158e3029ccad438edc90542f5d0`](https://copy.tgharbor.fyi/wallets/0x5db839eb1bb04158e3029ccad438edc90542f5d0/) | High turnover: 30-day volume 204.5x account value (filter: over 120x) | $124,494 | 0.0 | n/a | 204.5x |
| [`0x08a57ec956999eda3641ef64e513bf18899d3102`](https://copy.tgharbor.fyi/wallets/0x08a57ec956999eda3641ef64e513bf18899d3102/) | High-frequency / scalper: 267.2 fills/day (filter: 100 or more) | $118,660 | 267.2 | n/a | 49.0x |
| [`0xf3541e18b5660c9dc4906a5cd396ef1dc9295105`](https://copy.tgharbor.fyi/wallets/0xf3541e18b5660c9dc4906a5cd396ef1dc9295105/) | High-frequency / scalper: 361.5 fills/day (filter: 100 or more) | $104,013 | 361.5 | n/a | 26.5x |
| [`0x323f5af42fad4f877e84488b39443f42b964b88d`](https://copy.tgharbor.fyi/wallets/0x323f5af42fad4f877e84488b39443f42b964b88d/) | High turnover: 30-day volume 161.8x account value (filter: over 120x) | $80,385 | 83.1 | 18.2 h | 161.8x |
| [`0x487c7898c8c8362cf709fd468090a457a5b7b808`](https://copy.tgharbor.fyi/wallets/0x487c7898c8c8362cf709fd468090a457a5b7b808/) | High-frequency / scalper: 175.9 fills/day (filter: 100 or more) | $40,408 | 175.9 | 17.1 h | 7.1x |
| [`0x79d574537261c196312100f2161c68dd4ea569f7`](https://copy.tgharbor.fyi/wallets/0x79d574537261c196312100f2161c68dd4ea569f7/) | High-frequency / scalper: 121.3 fills/day (filter: 100 or more) | $21,381 | 121.3 | n/a | 14.0x |
| [`0x4675a6d0920adb300242db2d3de125623d0e5ec5`](https://copy.tgharbor.fyi/wallets/0x4675a6d0920adb300242db2d3de125623d0e5ec5/) | High turnover: 30-day volume 162.5x account value (filter: over 120x) | $21,220 | 0.0 | n/a | 162.5x |
| [`0x660e0670d461913ccea270fd357ce1f8bd656290`](https://copy.tgharbor.fyi/wallets/0x660e0670d461913ccea270fd357ce1f8bd656290/) | High-frequency / scalper: 111.5 fills/day (filter: 100 or more), 30-day volume 209.4x account value (filter: over 120x) | $20,899 | 111.5 | 1.9 h | 209.4x |
| [`0xc6698f97ca58b0f3edecd9a3aa75a3c43a734650`](https://copy.tgharbor.fyi/wallets/0xc6698f97ca58b0f3edecd9a3aa75a3c43a734650/) | High turnover: 30-day volume 146.9x account value (filter: over 120x) | $15,432 | 22.1 | 14.0 h | 146.9x |
| [`0x91344baffce7b403d57a6d7260f500a4d501f73b`](https://copy.tgharbor.fyi/wallets/0x91344baffce7b403d57a6d7260f500a4d501f73b/) | Short holding time: median hold 9.4m (filter: under 30m) | $13,712 | 89.2 | 9.4 min | 18.8x |
| [`0xa3b04fafea87415ef93de279d5bc3a7a190064d9`](https://copy.tgharbor.fyi/wallets/0xa3b04fafea87415ef93de279d5bc3a7a190064d9/) | High-frequency / scalper: 225.7 fills/day (filter: 100 or more) | $12,329 | 225.7 | 9.4 h | 25.0x |
| [`0x1f7e31daa404371dd63d5ac04c056ae811ff0bc9`](https://copy.tgharbor.fyi/wallets/0x1f7e31daa404371dd63d5ac04c056ae811ff0bc9/) | High-frequency / scalper: 131.1 fills/day (filter: 100 or more), 30-day volume 121.6x account value (filter: over 120x) | $11,158 | 131.1 | n/a | 121.6x |
| [`0x5ab8f4c10464d226f7cca2213302c7aadce455ef`](https://copy.tgharbor.fyi/wallets/0x5ab8f4c10464d226f7cca2213302c7aadce455ef/) | High-frequency / scalper: 412.6 fills/day (filter: 100 or more), 30-day volume 137.1x account value (filter: over 120x) | $10,441 | 412.6 | 14.1 h | 137.1x |
| [`0x3d97425303dc382923335758f7524a0ef1b970d5`](https://copy.tgharbor.fyi/wallets/0x3d97425303dc382923335758f7524a0ef1b970d5/) | High-frequency / scalper: 399.1 fills/day (filter: 100 or more) | $9,383 | 399.1 | n/a | 21.8x |
| [`0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf`](https://copy.tgharbor.fyi/wallets/0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf/) | High turnover: 30-day volume 215.6x account value (filter: over 120x) | $6,908 | 0.0 | n/a | 215.6x |
| [`0x34ffa20a0893afb2c186864df704a8f5b0add738`](https://copy.tgharbor.fyi/wallets/0x34ffa20a0893afb2c186864df704a8f5b0add738/) | Short holding time: median hold 0.1m (filter: under 30m) | $6,066 | 31.6 | 0.1 min | 66.4x |
| [`0x6fde95f9f7f7e5402bdaba710baf31bbc150107e`](https://copy.tgharbor.fyi/wallets/0x6fde95f9f7f7e5402bdaba710baf31bbc150107e/) | High-frequency / scalper: 252.2 fills/day (filter: 100 or more) | $5,781 | 252.2 | n/a | 85.9x |
| [`0x0b1c3722b601d811edc9fff00320a33cb78d83f0`](https://copy.tgharbor.fyi/wallets/0x0b1c3722b601d811edc9fff00320a33cb78d83f0/) | High-frequency / scalper: 118.3 fills/day (filter: 100 or more) | $363 | 118.3 | 6.0 h | 42.4x |

## Methodology

A wallet is copyable when it passes all three rules:

| Rule | Passes | Why it matters |
| --- | --- | --- |
| Pace | <100 fills/day | A follower cannot keep up with hundreds of fills, and each one costs fees |
| Holding time | >=30 min median hold | On a shorter trade, the delay in copying takes a large share of the move |
| Turnover | <=120x 30-day volume / account value | Fees grow with volume and can eat the whole edge |

Copyable wallets are then split by style. **Swing** means at most 30 fills a day, a median hold of at least 60 minutes, turnover up to 50x and drawdown up to 25%. The rest are **Intraday**.

Read the numbers with these limits in mind:

- **Fills and holding time come from a two-day sample.** `0.0` fills per day means no fills in that window. A median hold needs a position that was both opened and closed inside it, so it is often missing.
- **A missing value does not fail a rule.** 57 of the 60 copyable wallets here have no measured median hold. They passed on pace and turnover only.
- **This is not a random sample.** Wallets are tracked because they were already profitable, so the list says nothing about how the average Hyperliquid trader does.
- **The list changes.** Wallets join and leave it. For a backtest, use the snapshot from the date you start at, not today's list.

### Columns

| Column | Meaning |
| --- | --- |
| `address` | Wallet address, lower case |
| `copyable` | `true` if no rule above was broken |
| `style` | `swing`, `intraday` or `scalp` (filtered) |
| `filter_reason` | The broken rules with this wallet's figures. Empty for copyable wallets |
| `pnl_30d_usd`, `pnl_90d_usd` | Perpetuals PnL over 30 and 90 days |
| `max_dd_pct` | Largest 90-day drawdown of PnL, as a percentage of peak account value |
| `account_value_usd` | Account value |
| `fills_per_day` | Average fills per day in the sample |
| `median_hold_min` | Median holding time in minutes. Empty if not measured |
| `turnover_ratio` | 30-day volume divided by account value |
| `eligible` | Whether CopyHarbor can follow the account now. `false` for filtered wallets, portfolio margin and accounts with too little equity. Empty if unknown |
| `report_url` | Wallet report on CopyHarbor |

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
