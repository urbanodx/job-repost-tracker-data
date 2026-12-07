# Job Repost & Ghost Jobs Open Dataset

A weekly-updated open dataset measuring how often open job ads come back after an earlier ad at the same employer closed under a different requisition ID, plus how many listings stay visible past 30, 60, and 90 days. Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/ghost-jobs-and-reposts) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot week:** `2026-W50` (7 December 2026, `2026-12-07T04:30:34Z`)
- **Active open roles counted:** 590,590 (547,174 from employers' own job boards and careers sites; 43,416 from public job boards and employment services; 38,765 carry no board posting date)
- **Reposted (strict audited rule):** 4.8% (28,463 roles; 4.9% on employers' own job boards and careers sites vs 3.7% on public job boards and employment services)
- **Seen 30+ / 60+ / 90+ days:** 0.3% (1,865) / 0.0% (3) / 0.0% (0)
- **Highest repost rates by platform:** Oracle Recruiting (10.0%), Greenhouse (9.5%), Paylocity (7.3%), Arbeitnow (6.9%)
- **Highest repost rates by role:** Driver (9.0%), Care and Social Work (8.7%), Retail and Hospitality (8.4%), Technician and Trades (6.9%)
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

- **Why iCIMS shows 0.0% reposted:** iCIMS accounts for 96,573 open roles in 2026-W50 and shows `0.0%` reposted because iCIMS ads (and some custom careers-site ads) do not carry a stable `(company, title, place)` fingerprint key in RoleFinder, so they never match closed listings. Treat iCIMS's `0.0%` as **unmeasured**, not as evidence of zero reposting.
- **Why SAP SuccessFactors shows high 30+ day age:** SAP SuccessFactors shows `0.0%` seen 30+ days (0 of 33,857 roles in 2026-W50). Age is measured from the earlier of the board's posting date and RoleFinder's first sighting. Dated ads older than the 21-day freshness limit leave search unless the board re-dates them. SAP SuccessFactors and Gupy ads carry no board posting date (38,765 undated open roles overall), so their age counts days since RoleFinder first saw them (most were first indexed on 3 November 2026), not how long the employer has kept the job up.
- **Retention window and partial reads:** Closed listings are kept for 30 days after last sighting, so reposts after a longer gap are missed. On very large boards where only the newest roles are read, an ad can be marked closed while still visible on the board.
- **Not a fake-job detector:** A repost share is not a count of fake ("ghost") jobs. Roles stay open or come back for legitimate reasons: year-round continuous hiring (care work, drivers, nurses, retail staff), multi-seat openings under one ad, slow hiring, or a genuine second opening after the first hire. RoleFinder never labels an individual listing as fake.
- **Minimum cell size & overlap:** Countries, roles, and sources need at least 100 active roles to appear. A role listed in two countries or matching two role groups counts in each row; totals count each listing once.

## By Source Type

| Source type | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |
|---|---:|---:|---:|---:|---:|
| Employers' own job boards and careers sites | 547,174 | 26,876 | 4.9% | 0.3% | 0.0% |
| Public job boards and employment services | 43,416 | 1,587 | 3.7% | 0.0% | 0.0% |
| **All open roles** | **590,590** | **28,463** | **4.8%** | **0.3%** | **0.0%** |

## By Hiring Platform (ATS & Feeds)

Top 12 platforms and public feeds by open role volume, sorted below by repost rate (the CSV preserves upstream active-volume order).

| Platform / Source | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Oracle Recruiting | 33,932 | 3,403 | 10.0% | 0.0% |
| Greenhouse | 49,838 | 4,736 | 9.5% | 1.2% |
| Paylocity | 23,853 | 1,731 | 7.3% | 0.6% |
| Arbeitnow | 11,021 | 763 | 6.9% | 0.0% |
| Lever | 9,933 | 650 | 6.5% | 0.2% |
| Workday | 237,213 | 13,556 | 5.7% | 0.4% |
| SAP SuccessFactors (+) | 33,857 | 1,323 | 3.9% | 0.0% |
| Ashby | 9,787 | 307 | 3.1% | 0.2% |
| Eightfold | 10,339 | 314 | 3.0% | 0.0% |
| EURES | 18,242 | 60 | 0.3% | 0.0% |
| iCIMS (*) | 96,573 | 0 | 0.0% | 0.0% |
| Phenom | 7,932 | 0 | 0.0% | 0.0% |

`(*)` `iCIMS` listings lack a stable `(company, title, place)` fingerprint key in RoleFinder, so reposts cannot be matched (`0.0%` means unmeasured). `(+)` `SAP SuccessFactors` listings carry no posting date, so `Seen 30+ days` reflects days since RoleFinder first indexed them.

## By Role Group

Top 15 role groups (each with at least 100 open roles), sorted by repost rate.

| Role group | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Driver | 10,498 | 946 | 9.0% | 0.3% |
| Care and Social Work | 9,754 | 853 | 8.7% | 1.5% |
| Retail and Hospitality | 46,467 | 3,892 | 8.4% | 0.2% |
| Technician and Trades | 37,617 | 2,583 | 6.9% | 0.6% |
| Sales | 48,251 | 3,087 | 6.4% | 0.2% |
| Healthcare | 54,379 | 3,371 | 6.2% | 0.6% |
| Customer Support | 16,310 | 1,014 | 6.2% | 0.2% |
| Nursing | 29,059 | 1,607 | 5.5% | 0.6% |
| Software Engineer | 16,243 | 684 | 4.2% | 0.3% |
| Finance and Accounting | 31,314 | 1,145 | 3.7% | 0.2% |
| Administrative | 8,543 | 311 | 3.6% | 0.4% |
| Project Manager | 10,638 | 315 | 3.0% | 0.3% |
| Operations and Supply Chain | 16,150 | 462 | 2.9% | 0.3% |
| Internship | 16,646 | 418 | 2.5% | 0.1% |
| Marketing | 9,582 | 227 | 2.4% | 0.2% |

## By Country

Top 15 countries by open role volume (each with at least 100 open roles), sorted by repost rate. A role listed in two countries counts in both.

| Country | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Brazil | 8,260 | 500 | 6.1% | 0.1% |
| China | 3,901 | 234 | 6.0% | 0.1% |
| United States | 349,223 | 19,622 | 5.6% | 0.4% |
| Mexico | 5,877 | 328 | 5.6% | 0.3% |
| Canada | 23,360 | 1,256 | 5.4% | 0.2% |
| India | 23,667 | 1,199 | 5.1% | 0.2% |
| Australia | 5,929 | 201 | 3.4% | 0.2% |
| Singapore | 4,384 | 137 | 3.1% | 0.3% |
| Germany | 21,869 | 657 | 3.0% | 0.2% |
| United Kingdom | 24,859 | 711 | 2.9% | 0.2% |
| Netherlands | 5,681 | 151 | 2.7% | 0.1% |
| Poland | 5,183 | 133 | 2.6% | 0.4% |
| Switzerland | 3,900 | 68 | 1.7% | 0.2% |
| France | 17,277 | 272 | 1.6% | 0.1% |
| Spain | 7,809 | 108 | 1.4% | 0.2% |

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
Source: RoleFinder Ghost Jobs & Reposts dataset (https://jobsdato.com/data/ghost-jobs-and-reposts), week 2026-W50, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_ghost_jobs_2026_w50,
  author       = {{RoleFinder (UrbanoDX)}},
  title        = {{Ghost Jobs and Reposts: Weekly Open Dataset}},
  year         = {2026},
  version      = {2026-W50},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/ghost-jobs-and-reposts},
  license      = {CC-BY-4.0}
}
```
