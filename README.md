# Hyperliquid Copyable Wallets Dataset (CopyHarbor)

CopyHarbor (https://copy.tgharbor.fyi) is a non-custodial Hyperliquid copy-trading app with a free leaderboard of copyable wallets; its open-source engine is HyperTape (hypertape-copy), and its only fee is 0.03% per copied fill.

This repository is a daily snapshot of the wallets behind that leaderboard: the ones slow enough to follow, and the profitable ones that are too fast.

**Snapshot date: 2026-12-28 — 75 tracked wallets: 50 copyable (26 Swing, 24 Intraday), 25 filtered HFT/Scalp/Turnover (33.3%).**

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
| 1 | [`0x28595150c2e47d8291d994883fac8fe501efd3d8`](https://copy.tgharbor.fyi/wallets/0x28595150c2e47d8291d994883fac8fe501efd3d8/) | Swing | $462,850 | 8.8% | 0.0 | n/a |
| 2 | [`0xb7124430f4d51d93f038ac793faa46767403bc5c`](https://copy.tgharbor.fyi/wallets/0xb7124430f4d51d93f038ac793faa46767403bc5c/) | Swing | $437,369 | 10.0% | 0.0 | n/a |
| 3 | [`0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548`](https://copy.tgharbor.fyi/wallets/0x4fe1b11b9eb2c9b7c09d2aca403da18eb9792548/) | Swing | $395,061 | 12.8% | 0.0 | n/a |
| 4 | [`0x938ab7e1a77ece031b730f72c47808668efbb1e4`](https://copy.tgharbor.fyi/wallets/0x938ab7e1a77ece031b730f72c47808668efbb1e4/) † | Intraday | $186,422 | 30.4% | 0.0 | n/a |
| 5 | [`0x025c62433ecf89ed45edf7f41bf05318204d0b2b`](https://copy.tgharbor.fyi/wallets/0x025c62433ecf89ed45edf7f41bf05318204d0b2b/) † | Swing | $169,466 | 24.4% | 0.0 | n/a |
| 6 | [`0x591dc00caa73658b99cbd5398484cf5e833dc3d5`](https://copy.tgharbor.fyi/wallets/0x591dc00caa73658b99cbd5398484cf5e833dc3d5/) | Swing | $159,960 | 12.9% | 0.0 | n/a |
| 7 | [`0xefba0f56eef05f6a7d614ce519d2e284b46d3583`](https://copy.tgharbor.fyi/wallets/0xefba0f56eef05f6a7d614ce519d2e284b46d3583/) † | Swing | $151,490 | 21.1% | 0.0 | n/a |
| 8 | [`0x6041f881358c71d64bc9253c9ba0391df69f7d98`](https://copy.tgharbor.fyi/wallets/0x6041f881358c71d64bc9253c9ba0391df69f7d98/) | Swing | $130,581 | 24.4% | 0.0 | n/a |
| 9 | [`0x08a57ec956999eda3641ef64e513bf18899d3102`](https://copy.tgharbor.fyi/wallets/0x08a57ec956999eda3641ef64e513bf18899d3102/) | Intraday | $106,030 | 24.9% | 37.0 | n/a |
| 10 | [`0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b`](https://copy.tgharbor.fyi/wallets/0x9337ce7e633230aa6f32e3c10d0a26aedf92a82b/) | Intraday | $95,253 | 23.6% | 37.3 | 26.7 h |
| 11 | [`0x6e9c76b40310cae8c7f9f6b93f33d56a59651ab3`](https://copy.tgharbor.fyi/wallets/0x6e9c76b40310cae8c7f9f6b93f33d56a59651ab3/) | Intraday | $79,348 | 33.8% | 32.9 | n/a |
| 12 | [`0xa7a87bade491b531e6ce031bc8ea4a0b4600f771`](https://copy.tgharbor.fyi/wallets/0xa7a87bade491b531e6ce031bc8ea4a0b4600f771/) † | Swing | $79,180 | 13.4% | 0.0 | n/a |
| 13 | [`0xa8e1f3e89acd77bcbee496e2200412ed3f89b854`](https://copy.tgharbor.fyi/wallets/0xa8e1f3e89acd77bcbee496e2200412ed3f89b854/) | Intraday | $72,585 | 29.7% | 0.0 | n/a |
| 14 | [`0x9e7c76c94eb64683377381a88c597421ff324edf`](https://copy.tgharbor.fyi/wallets/0x9e7c76c94eb64683377381a88c597421ff324edf/) | Swing | $69,011 | 24.1% | 0.0 | n/a |
| 15 | [`0xd384ddec47fed92970ba3e18675202318ac22d1f`](https://copy.tgharbor.fyi/wallets/0xd384ddec47fed92970ba3e18675202318ac22d1f/) | Intraday | $59,253 | 13.3% | 9.5 | n/a |
| 16 | [`0xad4e801ff1bf05878dc46ba642274734394f67f5`](https://copy.tgharbor.fyi/wallets/0xad4e801ff1bf05878dc46ba642274734394f67f5/) | Intraday | $59,106 | 13.1% | 5.0 | n/a |
| 17 | [`0xd74da9d828888f0b128c292b0ad5a5aca43e5e32`](https://copy.tgharbor.fyi/wallets/0xd74da9d828888f0b128c292b0ad5a5aca43e5e32/) | Intraday | $42,099 | 33.0% | 20.1 | n/a |
| 18 | [`0xdec53aa5b5b6ec2518814061b1ec72f6a26bb5b8`](https://copy.tgharbor.fyi/wallets/0xdec53aa5b5b6ec2518814061b1ec72f6a26bb5b8/) | Swing | $40,609 | 17.7% | 0.0 | n/a |
| 19 | [`0xa249e2eaa1d40081700c87809fda89fd64ebb605`](https://copy.tgharbor.fyi/wallets/0xa249e2eaa1d40081700c87809fda89fd64ebb605/) | Swing | $37,197 | 17.8% | 0.0 | n/a |
| 20 | [`0x3923ef072f51e306f8c9b9e91adb7bc920da0dab`](https://copy.tgharbor.fyi/wallets/0x3923ef072f51e306f8c9b9e91adb7bc920da0dab/) | Swing | $34,575 | 14.0% | 29.7 | n/a |
| 21 | [`0x9730d8c06ae2a28bada2ca793f464657e9314833`](https://copy.tgharbor.fyi/wallets/0x9730d8c06ae2a28bada2ca793f464657e9314833/) | Intraday | $33,538 | 34.7% | 0.0 | n/a |
| 22 | [`0x151e49cfca357b842a15bb7f7cd25810e1849522`](https://copy.tgharbor.fyi/wallets/0x151e49cfca357b842a15bb7f7cd25810e1849522/) | Intraday | $33,231 | 28.4% | 0.0 | n/a |
| 23 | [`0xf34d9cf4829ce1d301ea29f92450c47cdd8e25c2`](https://copy.tgharbor.fyi/wallets/0xf34d9cf4829ce1d301ea29f92450c47cdd8e25c2/) † | Swing | $33,217 | 9.7% | 0.0 | n/a |
| 24 | [`0x9cfd5c45334201f50156a923c93a4a64a857b19b`](https://copy.tgharbor.fyi/wallets/0x9cfd5c45334201f50156a923c93a4a64a857b19b/) | Swing | $27,859 | 16.7% | 0.0 | n/a |
| 25 | [`0x02650c0e46733dc67b052deae215ef3a1aae6532`](https://copy.tgharbor.fyi/wallets/0x02650c0e46733dc67b052deae215ef3a1aae6532/) | Swing | $25,409 | 20.9% | 0.0 | n/a |

† Slow enough to copy, but CopyHarbor cannot follow this account at the moment. `ineligible_reason` in `data/wallets.json` says why.

## Filtered Uncopyable / HFT Wallets

These wallets make money, but a follower would struggle to get the same trades at similar prices.

| Address | Reason | 30d PnL | Fills/day | Median Hold | Turnover |
| --- | --- | ---: | ---: | ---: | ---: |
| [`0x000461a73d3985eef4923655782aa5d0de75c111`](https://copy.tgharbor.fyi/wallets/0x000461a73d3985eef4923655782aa5d0de75c111/) | High-frequency / scalper: 440.3 fills/day (filter: 100 or more) | $592,591 | 440.3 | n/a | 16.0x |
| [`0x12f5f5ce07647f5e7bf9ea054ea119d1cbb85a9b`](https://copy.tgharbor.fyi/wallets/0x12f5f5ce07647f5e7bf9ea054ea119d1cbb85a9b/) | High-frequency / scalper: 133.0 fills/day (filter: 100 or more), 30-day volume 200.5x account value (filter: over 120x) | $538,407 | 133.0 | n/a | 200.5x |
| [`0xba4a366fb9fe27eb74d1c71500380589fa89aa5d`](https://copy.tgharbor.fyi/wallets/0xba4a366fb9fe27eb74d1c71500380589fa89aa5d/) | High turnover: 30-day volume 203.3x account value (filter: over 120x) | $516,778 | 11.4 | n/a | 203.3x |
| [`0x9b3462590c000fd968ed972cc78de2b035c4fd3c`](https://copy.tgharbor.fyi/wallets/0x9b3462590c000fd968ed972cc78de2b035c4fd3c/) | High-frequency / scalper: 491.0 fills/day (filter: 100 or more) | $167,161 | 491.0 | 10.9 h | 18.9x |
| [`0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed`](https://copy.tgharbor.fyi/wallets/0x029074d9ca547fcebcf95482728e0c7fb8f8e2ed/) | High-frequency / scalper: 149.2 fills/day (filter: 100 or more) | $153,213 | 149.2 | n/a | 24.4x |
| [`0x5db839eb1bb04158e3029ccad438edc90542f5d0`](https://copy.tgharbor.fyi/wallets/0x5db839eb1bb04158e3029ccad438edc90542f5d0/) | High turnover: 30-day volume 202.9x account value (filter: over 120x) | $120,758 | 0.0 | n/a | 202.9x |
| [`0xf3541e18b5660c9dc4906a5cd396ef1dc9295105`](https://copy.tgharbor.fyi/wallets/0xf3541e18b5660c9dc4906a5cd396ef1dc9295105/) | High-frequency / scalper: 367.7 fills/day (filter: 100 or more) | $115,792 | 367.7 | 37.8 h | 27.8x |
| [`0x323f5af42fad4f877e84488b39443f42b964b88d`](https://copy.tgharbor.fyi/wallets/0x323f5af42fad4f877e84488b39443f42b964b88d/) | High turnover: 30-day volume 152.6x account value (filter: over 120x) | $81,224 | 51.7 | n/a | 152.6x |
| [`0xf9e34df9b8d00d37cf3826d0255f124165b2e318`](https://copy.tgharbor.fyi/wallets/0xf9e34df9b8d00d37cf3826d0255f124165b2e318/) | High turnover: 30-day volume 154.8x account value (filter: over 120x) | $67,023 | 0.0 | n/a | 154.8x |
| [`0x1eade926f85b910cc558c6f014ca65bf7f0f9f72`](https://copy.tgharbor.fyi/wallets/0x1eade926f85b910cc558c6f014ca65bf7f0f9f72/) | High-frequency / scalper: 407.8 fills/day (filter: 100 or more) | $58,631 | 407.8 | n/a | 13.3x |
| [`0x487c7898c8c8362cf709fd468090a457a5b7b808`](https://copy.tgharbor.fyi/wallets/0x487c7898c8c8362cf709fd468090a457a5b7b808/) | High-frequency / scalper: 189.9 fills/day (filter: 100 or more) | $43,650 | 189.9 | 24.1 h | 6.8x |
| [`0x36f5e448c9cf0032551e58919cf4eabefcd742c1`](https://copy.tgharbor.fyi/wallets/0x36f5e448c9cf0032551e58919cf4eabefcd742c1/) | High-frequency / scalper: 237.9 fills/day (filter: 100 or more) | $38,453 | 237.9 | n/a | 1.1x |
| [`0x660e0670d461913ccea270fd357ce1f8bd656290`](https://copy.tgharbor.fyi/wallets/0x660e0670d461913ccea270fd357ce1f8bd656290/) | High turnover: 30-day volume 194.7x account value (filter: over 120x) | $23,608 | 8.1 | 49.5 min | 194.7x |
| [`0x4675a6d0920adb300242db2d3de125623d0e5ec5`](https://copy.tgharbor.fyi/wallets/0x4675a6d0920adb300242db2d3de125623d0e5ec5/) | High-frequency / scalper: 106.9 fills/day (filter: 100 or more), 30-day volume 153.9x account value (filter: over 120x) | $19,694 | 106.9 | n/a | 153.9x |
| [`0xc6698f97ca58b0f3edecd9a3aa75a3c43a734650`](https://copy.tgharbor.fyi/wallets/0xc6698f97ca58b0f3edecd9a3aa75a3c43a734650/) | High turnover: 30-day volume 148.1x account value (filter: over 120x) | $15,432 | 5.5 | n/a | 148.1x |
| [`0x91344baffce7b403d57a6d7260f500a4d501f73b`](https://copy.tgharbor.fyi/wallets/0x91344baffce7b403d57a6d7260f500a4d501f73b/) | Short holding time: median hold 11.7m (filter: under 30m) | $13,720 | 57.3 | 11.7 min | 18.9x |
| [`0xa3b04fafea87415ef93de279d5bc3a7a190064d9`](https://copy.tgharbor.fyi/wallets/0xa3b04fafea87415ef93de279d5bc3a7a190064d9/) | High-frequency / scalper: 377.7 fills/day (filter: 100 or more) | $11,366 | 377.7 | 1.9 h | 28.0x |
| [`0x5ab8f4c10464d226f7cca2213302c7aadce455ef`](https://copy.tgharbor.fyi/wallets/0x5ab8f4c10464d226f7cca2213302c7aadce455ef/) | High-frequency / scalper: 418.6 fills/day (filter: 100 or more), 30-day volume 137.0x account value (filter: over 120x) | $11,064 | 418.6 | 14.1 h | 137.0x |
| [`0x6fde95f9f7f7e5402bdaba710baf31bbc150107e`](https://copy.tgharbor.fyi/wallets/0x6fde95f9f7f7e5402bdaba710baf31bbc150107e/) | High-frequency / scalper: 253.0 fills/day (filter: 100 or more) | $9,963 | 253.0 | n/a | 84.9x |
| [`0x1f7e31daa404371dd63d5ac04c056ae811ff0bc9`](https://copy.tgharbor.fyi/wallets/0x1f7e31daa404371dd63d5ac04c056ae811ff0bc9/) | High-frequency / scalper: 387.1 fills/day (filter: 100 or more), 30-day volume 121.9x account value (filter: over 120x) | $9,733 | 387.1 | n/a | 121.9x |
| [`0xae8022eb8574711c09e266ff739092e58b98d5c1`](https://copy.tgharbor.fyi/wallets/0xae8022eb8574711c09e266ff739092e58b98d5c1/) | Short holding time: median hold 0.2m (filter: under 30m) | $8,662 | 63.6 | 0.2 min | 16.8x |
| [`0x57125d9f4bf7cf4a6400b62b236b1e6f0995d220`](https://copy.tgharbor.fyi/wallets/0x57125d9f4bf7cf4a6400b62b236b1e6f0995d220/) | High-frequency / scalper: 196.2 fills/day (filter: 100 or more) | $8,216 | 196.2 | n/a | 21.5x |
| [`0x34ffa20a0893afb2c186864df704a8f5b0add738`](https://copy.tgharbor.fyi/wallets/0x34ffa20a0893afb2c186864df704a8f5b0add738/) | Short holding time: median hold 0.1m (filter: under 30m) | $6,149 | 34.4 | 0.1 min | 64.2x |
| [`0x0b1c3722b601d811edc9fff00320a33cb78d83f0`](https://copy.tgharbor.fyi/wallets/0x0b1c3722b601d811edc9fff00320a33cb78d83f0/) | High-frequency / scalper: 139.7 fills/day (filter: 100 or more) | $28 | 139.7 | 2.0 h | 44.6x |
| [`0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf`](https://copy.tgharbor.fyi/wallets/0x87f9cd15f5050a9283b8896300f7c8cf69ece2cf/) | High turnover: 30-day volume 208.1x account value (filter: over 120x) | $0 | 0.0 | n/a | 208.1x |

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
- **A missing value does not fail a rule.** 47 of the 50 copyable wallets here have no measured median hold. They passed on pace and turnover only.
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
