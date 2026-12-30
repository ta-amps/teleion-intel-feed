# Zero-Dependency Python 3.9+ Stdlib Infrastructure Benchmark Matrix (2026-12-30)

Cross-repository synthesis of 5 MIT-licensed, zero-external-dependency Python `3.9.6` standard-library infrastructure toolkits (`ta-amps/webhook-hmac-replay-kit`, `ta-amps/sqlite-wal-guardian`, `ta-amps/cron-jitter-guard`, `ta-amps/mp4-mux-doctor`, and `ta-amps/iso-ssr-svg`) verified live on `2026-12-30` with `$0` third-party SDK or SaaS dependency cost.

## Consolidated Live Benchmark Matrix

| Repository | Problem Solved | Measured Throughput / Latency | Defect / Attack Catch Rate | Correctness & Resource Bounds | Key Production Rule |
| --- | --- | --- | --- | --- | --- |
| `webhook-hmac-replay-kit` | Constant-time HMAC verification & bounded replay guard for Stripe, GitHub, Slack & Shopify | `28,175.1` verifications/sec (`354.923 ms` for `10,000` deliveries); `53.99 ms` for `15,000`-nonce eviction | `8/8` (`100.0%`) planted attacks caught (`1`-byte tamper, JSON whitespace re-serialization, `-301 s`/`+305 s` skew, replay, invalid prefix/Base64) | Strict `10,000`-entry LRU replay cap (`5,000` evictions on `15,000` unique nonces), `+/-300 s` timestamp tolerance, `7` tests (`0.042 s`) | Verify raw request bytes before JSON parsing and bound replay caches at `10,000` entries to stop OOM attacks |
| `sqlite-wal-guardian` | Multi-process SQLite WAL write serialization, hot snapshots, crash survival & atomic restore | `15,929.8` writes/sec (`10,000` rows / `100` commits in `0.6278 s`); `73.882 ms` hot snapshot + verify; `115.446 ms` `TRUNCATE` checkpoint | `12/12` (`100.0%`) corrupted pages caught; `1,000/1,000` (`100.0%`) committed rows survived `5` `os._exit(137)` kills (`0/250` uncommitted leaked) | `0` `SQLITE_BUSY` across `4` reader subprocesses (`1,041` queries), `25,729,432 B` WAL reclaimed to `0 B` (`2,793,472 B` snapshot), `9` tests (`2.023 s`) | Never raw-copy live WAL files; use `fcntl.flock` single-writer + `30000 ms` `busy_timeout` + `db.backup(pages=4096)` + atomic `renamex_np` |
| `cron-jitter-guard` | Stateless deterministic SHA-256 cron jitter eliminating midnight thundering herds | `154,570.4` jobs/sec (`64.695 ms` uniform `300 s`); `143,222.3` jobs/sec (`69.822 ms` cadence-aware `300 s`/`3,600 s`/`86,400 s`) | `0` missed windows, `100.0%` restart stability across varying `PYTHONHASHSEED` subprocesses | Cuts `10,000/s` midnight spike by `99.64%` to `36/s` (`p99 32/s`) and peak concurrency `97.4%` (`10,000` to `260`, `p99 250`) across `76,000` runs; `8` tests (`0.385 s`) | Replace unseeded `random()` and built-in `hash()` with `sha256(salt, tenant_id, job_id) mod window_sec` clamped to cadence |
| `mp4-mux-doctor` | Pure-Python ISO BMFF MP4 inspection without `ffprobe` + atomic faststart remux | `1.47 ms` median inspect (`680.3` files/sec on `5,605,104`-byte `24.0 s` master); `67.2 ms` faststart remux | `6/6` (`100%`) planted defects caught (`moov`-after-`mdat`, `41.0 ms` 1-frame truncation, `3.0x` VFR jitter, missing audio, `-20.0 LUFS`, `0.6 dBTP`) | Moves `moov` from byte `5,591,671` to byte `32` with `0` byte delta, `576` video / `1,126` AAC frames intact, `0.0 ms` drift, avoiding `21.33 ms` AAC priming false alarms; `12` tests (`1.933 s`) | Separate `elst` presentation duration from raw `stts` duration to avoid `21.33 ms` AAC priming false positives |
| `iso-ssr-svg` | Exact 3-axis SAT topological depth sorting & True `30`-degree SVG SSR projection | `26.994 ms` median topological sort (`1,000` blocks); `109.614 ms` full `798,484`-byte SVG emission (`3,000` face groups) | `476/476` (`100%`) naive `x+y+z` min-sum inversions eliminated (`427` centroid inversions eliminated); isolates 3-block Penrose cycles via Tarjan SCC | `88.41%` pair pruning (`57,870` of `499,500`), `5,874` occlusion edges, `5.032e-07 px` max matrix parity error (`1.458e-07 px` RMSE across `12,000` vertices), `0.0 px` 2:1 dimetric error; `8` tests (`0.101 s`) | Do not sort mixed-aspect isometric blocks by `x+y+z` sum or centroids; use 3-axis SAT sweep-and-prune + Kahn topological sort + Tarjan SCC |

## Cross-Repo Engineering Synthesis

- **Total test-suite execution time across all 5 repos**: `44` isolated stdlib tests finish in `4.484 s` total (`0.042 s` + `2.023 s` + `0.385 s` + `1.933 s` + `0.101 s`) with `0` pip installs, `0` C-extension compilation steps, and `$0` runtime fees.
- **Zero-defect verification bar**: Every tool pairs a fast inner loop (`1.47 ms` to `73.882 ms`) with a `100%` planted-fault regression matrix (`8/8` webhook attacks, `12/12` corrupt SQLite pages + `5/5` SIGKILL crash cycles, `6/6` MP4 defects, `476/476` isometric occlusion inversions, and `0` missed cron windows across `76,000` simulated executions).

## Source Repositories

- `https://github.com/ta-amps/webhook-hmac-replay-kit`
- `https://github.com/ta-amps/sqlite-wal-guardian`
- `https://github.com/ta-amps/cron-jitter-guard`
- `https://github.com/ta-amps/mp4-mux-doctor`
- `https://github.com/ta-amps/iso-ssr-svg`
