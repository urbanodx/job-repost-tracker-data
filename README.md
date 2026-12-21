# Job Repost & Ghost Jobs Open Dataset

A weekly-updated open dataset measuring how often open job ads come back after an earlier ad at the same employer closed under a different requisition ID, plus how many listings stay visible past 30, 60, and 90 days. Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/ghost-jobs-and-reposts) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot week:** `2026-W52` (21 December 2026, `2026-12-21T04:30:00Z`)
- **Active open roles counted:** 595,477 (553,525 from employers' own job boards and careers sites; 41,952 from public job boards and employment services; 48,579 carry no board posting date)
- **Reposted (strict audited rule):** 5.9% (34,921 roles; 5.9% on employers' own job boards and careers sites vs 4.7% on public job boards and employment services)
- **Seen 30+ / 60+ / 90+ days:** 0.5% (3,066) / 0.0% (1) / 0.0% (0)
- **Highest repost rates by platform:** Oracle Recruiting (11.7%), Lever (11.4%), Paylocity (9.5%), Greenhouse (9.0%)
- **Highest repost rates by role:** Retail and Hospitality (10.5%), Driver (10.3%), Customer Support (8.7%), Healthcare (8.4%)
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

- **Why iCIMS shows 0.0% reposted:** iCIMS accounts for 71,222 open roles in 2026-W52 and shows `0.0%` reposted because iCIMS ads (and some custom careers-site ads) do not carry a stable `(company, title, place)` fingerprint key in RoleFinder, so they never match closed listings. Treat iCIMS's `0.0%` as **unmeasured**, not as evidence of zero reposting.
- **Why 30+ / 60+ / 90+ day shares are low (and shifted after 2026-W49):** Age is measured from the earlier of the board's posting date and RoleFinder's first sighting. Dated ads leave search 21 days after their posting date, and undated ads (48,579 open roles in 2026-W52, including SAP SuccessFactors and Gupy) leave 21 days after RoleFinder first saw them. Any listing still counted at 30+ days had its board posting date moved forward after RoleFinder first saw it (the board re-dates it). Starting with `2026-W50` (7 December 2026), undated roles follow this 21-day cap too; `2026-W49` kept undated roles open longer, so 30+, 60+, and 90+ day shares are lower from `2026-W50` onward.
- **Retention window and partial reads:** Closed listings are kept for 30 days after last sighting, so reposts after a longer gap are missed. On very large boards where only the newest roles are read, an ad can be marked closed while still visible on the board.
- **Not a fake-job detector:** A repost share is not a count of fake ("ghost") jobs. Roles stay open or come back for legitimate reasons: year-round continuous hiring (care work, drivers, nurses, retail staff), multi-seat openings under one ad, slow hiring, or a genuine second opening after the first hire. RoleFinder never labels an individual listing as fake.
- **Minimum cell size & overlap:** Countries, roles, and sources need at least 100 active roles to appear. A role listed in two countries or matching two role groups counts in each row; totals count each listing once.

## By Source Type

| Source type | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |
|---|---:|---:|---:|---:|---:|
| Employers' own job boards and careers sites | 553,525 | 32,932 | 5.9% | 0.6% | 0.0% |
| Public job boards and employment services | 41,952 | 1,989 | 4.7% | 0.0% | 0.0% |
| **All open roles** | **595,477** | **34,921** | **5.9%** | **0.5%** | **0.0%** |

## By Hiring Platform (ATS & Feeds)

Top 12 platforms and public feeds by open role volume, sorted below by repost rate (the CSV preserves upstream active-volume order).

| Platform / Source | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Oracle Recruiting | 34,918 | 4,092 | 11.7% | 0.0% |
| Lever | 9,925 | 1,128 | 11.4% | 0.6% |
| Paylocity | 24,852 | 2,353 | 9.5% | 0.8% |
| Greenhouse | 52,552 | 4,705 | 9.0% | 2.9% |
| Arbeitnow | 9,451 | 774 | 8.2% | 0.0% |
| Workday | 255,993 | 16,730 | 6.5% | 0.5% |
| SAP SuccessFactors | 43,671 | 2,062 | 4.7% | 0.0% |
| Eightfold | 11,107 | 486 | 4.4% | 0.0% |
| BambooHR | 7,667 | 336 | 4.4% | 0.1% |
| Ashby | 9,812 | 357 | 3.6% | 0.8% |
| EURES | 21,080 | 624 | 3.0% | 0.0% |
| iCIMS (*) | 71,222 | 0 | 0.0% | 0.0% |

`(*)` `iCIMS` listings lack a stable `(company, title, place)` fingerprint key in RoleFinder, so reposts cannot be matched (`0.0%` means unmeasured).

## By Role Group

Top 15 role groups (each with at least 100 open roles), sorted by repost rate.

| Role group | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Retail and Hospitality | 45,022 | 4,720 | 10.5% | 0.2% |
| Driver | 11,056 | 1,143 | 10.3% | 0.3% |
| Customer Support | 16,770 | 1,462 | 8.7% | 0.3% |
| Healthcare | 51,171 | 4,286 | 8.4% | 0.9% |
| Technician and Trades | 38,799 | 3,231 | 8.3% | 1.6% |
| Sales | 49,699 | 3,691 | 7.4% | 0.4% |
| Nursing | 28,525 | 1,919 | 6.7% | 0.4% |
| Software Engineer | 16,138 | 806 | 5.0% | 0.4% |
| Mechanical Engineer | 8,571 | 378 | 4.4% | 0.2% |
| Administrative | 8,475 | 355 | 4.2% | 0.4% |
| Finance and Accounting | 31,542 | 1,140 | 3.6% | 0.3% |
| Operations and Supply Chain | 17,145 | 580 | 3.4% | 0.3% |
| Internship | 16,394 | 560 | 3.4% | 0.3% |
| Project Manager | 11,367 | 379 | 3.3% | 0.4% |
| Marketing | 9,958 | 271 | 2.7% | 0.3% |

## By Country

Top 15 countries by open role volume (each with at least 100 open roles), sorted by repost rate. A role listed in two countries counts in both.

| Country | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Brazil | 8,309 | 654 | 7.9% | 0.2% |
| United States | 355,387 | 24,552 | 6.9% | 0.6% |
| Mexico | 5,738 | 366 | 6.4% | 0.1% |
| India | 25,342 | 1,488 | 5.9% | 0.2% |
| China | 4,257 | 223 | 5.2% | 0.1% |
| Canada | 22,649 | 1,165 | 5.1% | 0.2% |
| Sweden | 3,808 | 164 | 4.3% | 0.0% |
| Singapore | 4,256 | 161 | 3.8% | 0.4% |
| Germany | 21,481 | 780 | 3.6% | 0.2% |
| Australia | 5,378 | 190 | 3.5% | 0.2% |
| United Kingdom | 24,071 | 774 | 3.2% | 0.2% |
| France | 15,843 | 454 | 2.9% | 0.3% |
| Netherlands | 5,594 | 134 | 2.4% | 0.2% |
| Poland | 5,934 | 139 | 2.3% | 0.3% |
| Spain | 8,070 | 141 | 1.7% | 0.4% |

## Week by Week

All open roles, newest week first. From `2026-W50` (7 December 2026), undated roles leave search after 21 days too, lowering 30+ day shares compared with `2026-W49`.

| Week | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |
|---|---:|---:|---:|---:|---:|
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
Source: RoleFinder Ghost Jobs & Reposts dataset (https://jobsdato.com/data/ghost-jobs-and-reposts), week 2026-W52, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_ghost_jobs_2026_w52,
  author       = {{RoleFinder (UrbanoDX)}},
  title        = {{Ghost Jobs and Reposts: Weekly Open Dataset}},
  year         = {2026},
  version      = {2026-W52},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/ghost-jobs-and-reposts},
  license      = {CC-BY-4.0}
}
```
