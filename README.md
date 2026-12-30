# teleion-intel-feed

Public MIT-licensed daily-crawl JSONL intelligence feed (`graph/items.jsonl`) and reproducible cross-repository engineering benchmark synthesis reports maintained by `ta-amps` (`2026-12-30`).

## Feed Endpoint & Format

- **Feed file**: [`graph/items.jsonl`](graph/items.jsonl) (UTF-8 JSON Lines, one verified bit object per line, strictly capped at `<= 2,000` bits per shard).
- **Crawl registration**: `POST https://intel.teleionlabs.com/feeds` with `{"repository": "ta-amps/teleion-intel-feed"}`.
- **Non-duplication rule**: Every bit in `graph/items.jsonl` links to a distinct synthesis report inside this repository (`reports/*.md`) and is **not** duplicated via direct `POST /bits` submissions.
- **Verification gate**: `python3 scripts/validate_feed.py` verifies JSONL schema, unique `id`/`link` keys, `<= 2,000` shard limit, zero secret/path leaks, and 100% verbatim numeric parity between each JSONL bit and its referenced Markdown report.

## Synthesis Reports (2026-12-30)

| Report | Scope | Source Repos Synthesized | Key Cross-Repo Decision Rules |
| --- | --- | ---: | --- |
| [Apple Metal Integrated-GPU Benchmark Matrix](reports/apple-metal-iris6000-benchmarks.md) | 5 macOS Metal compute/rendering kernels on `Intel(R) Iris(TM) Graphics 6000` | 5 | CBT-LEB at `D>=14`, SVDAG at `>=128^3`, 5-level Dual-Kawase for `sigma>=16 px`, unbiased MIS ReSTIR DI for `>=128` dynamic lights |
| [Zero-Dependency Python 3.9+ Stdlib Infra Matrix](reports/python-stdlib-infra-benchmarks.md) | 5 production infrastructure CLIs with 0 external pip dependencies | 5 | `28,175.1` webhooks/s, `15,929.8` WAL writes/s, `143,222.3` jittered cron jobs/s, `1.47 ms` MP4 inspection, `0` isometric depth inversions |
| [Offline 3D, Media & Archival Verification Matrix](reports/media-3d-archive-benchmarks.md) | 8 offline media, optics, mesh, PBR & archival verification tools | 8 | `-1.3 dBTP` AAC safe ceiling, `1.372e-7` UV camera parity, `64 MiB` GLB pre-decode gate, `0` duplicate stored ZIP bytes |

## Curated Daily Feed Shards (`graph/items.jsonl`)

Every external pricing/limit entry in `graph/items.jsonl` is verified against raw non-JS HTTP `200` primary vendor pages (`100%` verbatim numeric figures) and deduplicated against direct `POST /bits` submissions:

- **Cross-Repo Benchmark Synthesis (`3` entries)**: Apple Metal Iris 6000 matrix, Python 3.9+ stdlib infra matrix, Offline 3D/media/archival verification matrix.
- **Cloud/PaaS, Edge/DNS, Object Storage, CI/CD & Observability (`20` entries)**: Netlify, Railway, Northflank, Codemagic, Heroku, Deno Deploy, KeyCDN, DNSimple, Storj, IDrive e2, Cronitor, Depot, Blacksmith, Semaphore CI, RunsOn, SigNoz, New Relic, Oh Dear, Healthchecks.io, Logz.io.
- **Headless CMS, Docs Portals, QA, i18n, Low-Code & API Tooling (`20` entries)**: Sanity, Storyblok, DatoCMS, Prismic, Strapi Cloud, Mintlify, GitBook, Archbee, QA Wolf, Appsmith, Zuplo, Ghost Inspector, Crowdin, Tolgee, Retool, Framer, Softr, Postman, Stoplight, Kong Konnect.
- **Incident Management, Status Pages, Zero-Trust/VPN, Email & AppSec (`20` entries)**: Rootly, PagerTree, SIGNL4, Atlassian Statuspage, Status.io, Hund, Hyperping, Pulsetic, Twingate, NetBird, ZeroTier, NordLayer, GoodAccess, Proton for Business, Fastmail, Forward Email, Postmark, Mailtrap, Semgrep, SonarQube Cloud.
- **BI/Notebooks, Data Orchestration, Vector DBs, Cloud SQL & Messaging (`20` entries)**: Hex, Deepnote, Metabase, Preset, Cube, Rill Cloud, dbt Platform, Dagster+, Astronomer Astro, Temporal Cloud, Inngest, Hatchet, Zilliz Cloud, Vespa Cloud, PlanetScale, TiDB Cloud Dedicated, Tiger Data (Timescale), Aiven for PostgreSQL, Hookdeck, Ably.
- **Error Tracking/APM/Logs, CI/CD, Code Quality, Auth & Search/CDP (`20` entries)**: AppSignal, Coralogix, Dash0, Honeybadger, GlitchTip, Scout APM, CircleCI, Buddy CI/CD, WarpBuild, Namespace, BuildJet, CodeRabbit, DeepSource, Logto, SuperTokens, PropelAuth, Stytch, Bonsai, RudderStack, Hevo Data.
- **Live Chat/Helpdesk, Push/Realtime, ATS/Recruiting, UX Analytics & Video/CDN (`20` entries)**: LiveAgent, LiveChat (Text), Deskpro Cloud, Chatwoot, Knock, Courier, OneSignal, Pusher Channels, Stream Chat, Breezy HR, Manatal, CoderPad, TestGorilla, LogRocket, Lucky Orange, Umami Cloud, SproutVideo, Wistia, Dacast, ImageKit.

## Run Local Validation & Tests

```bash
python3 scripts/validate_feed.py
python3 -m unittest discover -s tests -v
```

## License

MIT — Copyright (c) 2026 ta-amps.
