# Job Repost & Ghost Jobs Open Dataset

A weekly-updated open dataset measuring how often open job ads come back after an earlier ad at the same employer closed under a different requisition ID, plus how many listings stay visible past 30, 60, and 90 days. Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/ghost-jobs-and-reposts) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot week:** `2026-W53` (28 December 2026, `2026-12-28T04:30:00Z`)
- **Active open roles counted:** 494,368 (455,629 from employers' own job boards and careers sites; 38,739 from public job boards and employment services; 36,612 carry no board posting date)
- **Reposted (strict audited rule):** 6.0% (29,897 roles; 6.0% on employers' own job boards and careers sites vs 6.2% on public job boards and employment services)
- **Seen 30+ / 60+ / 90+ days:** 0.5% (2,272) / 0.0% (1) / 0.0% (0)
- **Highest repost rates by platform:** Oracle Recruiting (11.6%), Arbeitnow (9.8%), Lever (9.2%), Paylocity (7.9%)
- **Highest repost rates by role:** Retail and Hospitality (9.9%), Driver (9.5%), Customer Support (8.8%), Technician and Trades (8.7%)
- **Live interactive page & notes:** [https://jobsdato.com/data/ghost-jobs-and-reposts](https://jobsdato.com/data/ghost-jobs-and-reposts)

## Files

- [data/ghost-jobs-and-reposts.csv](data/ghost-jobs-and-reposts.csv): UTF-8 CSV table matching the live RoleFinder export (upstream active-volume row order)
- [data/ghost-jobs.json](data/ghost-jobs.json): structured JSON snapshot including population totals, methodology metadata, and notes
- [scripts/update.py](scripts/update.py): stdlib-only Python updater run automatically every Monday at 07:30 UTC

## Strict Audited Methodology

RoleFinder reads employers' own ATS boards (Workday, Greenhouse, Oracle Recruiting, Paylocity, SAP SuccessFactors, iCIMS, Eightfold, and others), direct careers sites, and public employment services around the clock. Duplicate copies of the same role across sources are merged before counting.

### What counts as a repost

An active listing counts as **reposted** only when **all four conditions** hold:

1. **Same employer, role, and location:** Its normalized `(company, title, place)` fingerprint matches a prior listing.
2. **At least 14 days apart:** The prior listing was first seen 14 days or more before the current listing.
3. **Closed first:** The prior listing was already gone (last seen before the new listing first appeared). If the earlier ad was still open when the new one appeared, it is treated as a parallel second opening, **not** a repost.
4. **Different requisition / job ID:** The new listing has a different job ID from the closed one. Reopening the same job ID at the same URL, moving the same job ID to a new URL, or mirroring it on a second careers site or feed is **excluded**.

### Platform caveats you must read before comparing rows

- **Why iCIMS shows 0.0% reposted:** iCIMS accounts for 43,732 open roles in 2026-W53 and shows `0.0%` reposted because iCIMS ads (and some custom careers-site ads) do not carry a stable `(company, title, place)` fingerprint key in RoleFinder, so they never match closed listings. Treat iCIMS's `0.0%` as **unmeasured**, not as evidence of zero reposting.
- **Why 30+ / 60+ / 90+ day shares are low (and shifted after 2026-W49):** Age is measured from the earlier of the board's posting date and RoleFinder's first sighting. Dated ads leave search 21 days after their posting date, and undated ads (36,612 open roles in 2026-W53, including SAP SuccessFactors and Gupy) leave 21 days after RoleFinder first saw them. Any listing still counted at 30+ days had its board posting date moved forward after RoleFinder first saw it (the board re-dates it). Starting with `2026-W50` (7 December 2026), undated roles follow this 21-day cap too; `2026-W49` kept undated roles open longer, so 30+, 60+, and 90+ day shares are lower from `2026-W50` onward.
- **Retention window and partial reads:** Closed listings are kept for 30 days after last sighting, so reposts after a longer gap are missed. On very large boards where only the newest roles are read, an ad can be marked closed while still visible on the board.
- **Not a fake-job detector:** A repost share is not a count of fake ("ghost") jobs. Roles stay open or come back for legitimate reasons: year-round continuous hiring (care work, drivers, nurses, retail staff), multi-seat openings under one ad, slow hiring, or a genuine second opening after the first hire. RoleFinder never labels an individual listing as fake.
- **Minimum cell size & overlap:** Countries, roles, and sources need at least 100 active roles to appear. A role listed in two countries or matching two role groups counts in each row; totals count each listing once.

## By Source Type

| Source type | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |
|---|---:|---:|---:|---:|---:|
| Employers' own job boards and careers sites | 455,629 | 27,499 | 6.0% | 0.5% | 0.0% |
| Public job boards and employment services | 38,739 | 2,398 | 6.2% | 0.0% | 0.0% |
| **All open roles** | **494,368** | **29,897** | **6.0%** | **0.5%** | **0.0%** |

## By Hiring Platform (ATS & Feeds)

Top 12 platforms and public feeds by open role volume, sorted below by repost rate (the CSV preserves upstream active-volume order).

| Platform / Source | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Oracle Recruiting | 29,345 | 3,396 | 11.6% | 0.0% |
| Arbeitnow | 8,290 | 810 | 9.8% | 0.0% |
| Lever | 8,093 | 744 | 9.2% | 0.6% |
| Paylocity | 23,987 | 1,886 | 7.9% | 0.6% |
| Greenhouse | 46,212 | 3,525 | 7.6% | 2.7% |
| Workday | 221,154 | 14,393 | 6.5% | 0.4% |
| SAP SuccessFactors | 32,925 | 1,778 | 5.4% | 0.0% |
| EURES | 19,804 | 925 | 4.7% | 0.0% |
| BambooHR | 6,518 | 261 | 4.0% | 0.0% |
| Ashby | 8,903 | 330 | 3.7% | 0.6% |
| Eightfold | 10,827 | 371 | 3.4% | 0.0% |
| iCIMS (*) | 43,732 | 0 | 0.0% | 0.0% |

`(*)` `iCIMS` listings lack a stable `(company, title, place)` fingerprint key in RoleFinder, so reposts cannot be matched (`0.0%` means unmeasured).

## By Role Group

Top 15 role groups (each with at least 100 open roles), sorted by repost rate.

| Role group | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Retail and Hospitality | 38,224 | 3,773 | 9.9% | 0.2% |
| Driver | 9,029 | 860 | 9.5% | 0.4% |
| Customer Support | 13,872 | 1,225 | 8.8% | 0.3% |
| Technician and Trades | 31,865 | 2,762 | 8.7% | 1.6% |
| Healthcare | 42,223 | 3,466 | 8.2% | 0.6% |
| Nursing | 22,730 | 1,742 | 7.7% | 0.4% |
| Sales | 41,911 | 3,047 | 7.3% | 0.3% |
| Software Engineer | 13,125 | 751 | 5.7% | 0.3% |
| Mechanical Engineer | 7,203 | 329 | 4.6% | 0.2% |
| Administrative | 7,038 | 315 | 4.5% | 0.3% |
| Finance and Accounting | 26,142 | 970 | 3.7% | 0.3% |
| Operations and Supply Chain | 14,624 | 524 | 3.6% | 0.2% |
| Internship | 13,145 | 467 | 3.6% | 0.2% |
| Project Manager | 9,469 | 325 | 3.4% | 0.6% |
| Marketing | 8,505 | 218 | 2.6% | 0.4% |

## By Country

Top 15 countries by open role volume (each with at least 100 open roles), sorted by repost rate. A role listed in two countries counts in both.

| Country | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Brazil | 6,573 | 619 | 9.4% | 0.1% |
| United States | 291,140 | 20,234 | 6.9% | 0.5% |
| Mexico | 4,910 | 331 | 6.7% | 0.2% |
| China | 3,975 | 259 | 6.5% | 0.1% |
| India | 20,891 | 1,312 | 6.3% | 0.2% |
| Canada | 18,594 | 909 | 4.9% | 0.3% |
| France | 14,131 | 644 | 4.6% | 0.5% |
| Germany | 19,013 | 777 | 4.1% | 0.2% |
| United Kingdom | 21,421 | 830 | 3.9% | 0.3% |
| Singapore | 3,697 | 143 | 3.9% | 0.4% |
| Australia | 4,729 | 174 | 3.7% | 0.3% |
| Netherlands | 4,450 | 151 | 3.4% | 0.2% |
| Spain | 6,443 | 170 | 2.6% | 0.2% |
| Poland | 5,167 | 135 | 2.6% | 0.3% |
| Sweden | 3,648 | 74 | 2.0% | 0.0% |

## Week by Week

All open roles, newest week first. From `2026-W50` (7 December 2026), undated roles leave search after 21 days too, lowering 30+ day shares compared with `2026-W49`.

| Week | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |
|---|---:|---:|---:|---:|---:|
| `2026-W53` | 494,368 | 29,897 | 6.0% | 0.5% | 0.0% |
| `2026-W52` | 595,477 | 34,921 | 5.9% | 0.5% | 0.0% |
| `2026-W51` | 577,803 | 33,925 | 5.9% | 0.4% | 0.0% |
| `2026-W50` | 590,590 | 28,463 | 4.8% | 0.3% | 0.0% |
| `2026-W49` | 675,227 | 30,421 | 4.5% | 1.9% | 0.0% |

## Data Schema

### `data/ghost-jobs-and-reposts.csv`

| Column | Type | Description |
|---|---|---|
| `week` | string | ISO week identifier of the snapshot (e.g. `2026-W49`) |
| `table` | string | Grouping slice: `total`, `source_type`, `country`, `role`, or `source` |
| `slug` | string | Stable machine identifier for the row |
| `name` | string | Human-readable label |
| `active` | integer | Active open listings in the snapshot |
| `open_30` | integer | Active listings seen 30 or more days |
| `open_60` | integer | Active listings seen 60 or more days |
| `open_90` | integer | Active listings seen 90 or more days |
| `reposted` | integer | Active listings matching a closed listing 14+ days earlier under another job ID |
| `share_open_30` | float | Percentage of `active` seen 30+ days (1 decimal place) |
| `share_open_60` | float | Percentage of `active` seen 60+ days (1 decimal place) |
| `share_open_90` | float | Percentage of `active` seen 90+ days (1 decimal place) |
| `share_reposted` | float | Percentage of `active` matching the strict repost rule (1 decimal place) |

## Using the Data

### Download CSV or JSON directly

```bash
curl -sSLO https://raw.githubusercontent.com/urbanodx/job-repost-tracker-data/pro/data/ghost-jobs-and-reposts.csv
curl -sSLO https://raw.githubusercontent.com/urbanodx/job-repost-tracker-data/pro/data/ghost-jobs.json
```

### Query with Python (stdlib only)

```python
import csv, urllib.request

url = "https://raw.githubusercontent.com/urbanodx/job-repost-tracker-data/pro/data/ghost-jobs-and-reposts.csv"
lines = urllib.request.urlopen(url).read().decode("utf-8").splitlines()
rows = [r for r in csv.DictReader(lines) if r['table'] == 'source' and r['slug'] != 'icims']
for r in sorted(rows, key=lambda x: -float(x['share_reposted'])):
    print(f"{r['name']:30s} {float(r['share_reposted']):5.1f}%  ({int(r['reposted']):,} / {int(r['active']):,})")
```

### Query with DuckDB

```sql
SELECT name, active, reposted, share_reposted
FROM read_csv_auto('https://raw.githubusercontent.com/urbanodx/job-repost-tracker-data/pro/data/ghost-jobs-and-reposts.csv')
WHERE "table" = 'role'
ORDER BY share_reposted DESC;
```

### Query with jq

```bash
curl -sS https://raw.githubusercontent.com/urbanodx/job-repost-tracker-data/pro/data/ghost-jobs.json | \
  jq -r '.by_ats | sort_by(-.share_reposted)[] | "\(.share_reposted)%\t\(.reposted)/\(.active)\t\(.name) (\(.slug))"'
```

## Citation & License

This dataset and repository are licensed under the [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) license (see [LICENSE](LICENSE)). You are free to share, chart, analyze, and adapt the data for any purpose, including journalism and commercial research, with attribution linking to [RoleFinder (https://jobsdato.com/data/ghost-jobs-and-reposts)](https://jobsdato.com/data/ghost-jobs-and-reposts).

Suggested attribution line:

```text
Source: RoleFinder Ghost Jobs & Reposts dataset (https://jobsdato.com/data/ghost-jobs-and-reposts), week 2026-W53, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_ghost_jobs_2026_w53,
  author       = {{RoleFinder (UrbanoDX)}},
  title        = {{Ghost Jobs and Reposts: Weekly Open Dataset}},
  year         = {2026},
  version      = {2026-W53},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/ghost-jobs-and-reposts},
  license      = {CC-BY-4.0}
}
```
