# Job Repost & Ghost Jobs Open Dataset

A weekly-updated open dataset measuring how often open job ads come back after an earlier ad at the same employer closed under a different requisition ID, plus how many listings stay visible past 30, 60, and 90 days. Published by [RoleFinder (jobsdato.com)](https://jobsdato.com/data/ghost-jobs-and-reposts) under **CC BY 4.0**.

## Latest Snapshot

- **Snapshot week:** `2026-W49` (4 December 2026, `2026-12-04T16:02:39Z`)
- **Active open roles counted:** 675,227 (560,520 from employers' own job boards and careers sites; 114,707 from public job boards and employment services; 51,225 carry no board posting date)
- **Reposted (strict audited rule):** 4.5% (30,421 roles; 4.7% on employers' own job boards and careers sites vs 3.6% on public job boards and employment services)
- **Seen 30+ / 60+ / 90+ days:** 1.9% (13,035) / 0.0% (139) / 0.0% (71)
- **Highest repost rates by platform:** Oracle Recruiting (10.0%), JobTech (Arbetsförmedlingen) (9.2%), Greenhouse (9.1%), Paylocity (7.0%)
- **Highest repost rates by role:** Care and Social Work (9.6%), Driver (8.1%), Retail and Hospitality (7.5%), Technician and Trades (6.6%)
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

- **Why iCIMS shows 0.0% reposted:** iCIMS accounts for 97,702 open roles in 2026-W49 and shows `0.0%` reposted because iCIMS ads (and some custom careers-site ads) do not carry a stable `(company, title, place)` fingerprint key in RoleFinder, so they never match closed listings. Treat iCIMS's `0.0%` as **unmeasured**, not as evidence of zero reposting.
- **Why SAP SuccessFactors shows high 30+ day age:** SAP SuccessFactors shows `26.7%` seen 30+ days (11,154 of 41,799 roles in 2026-W49). Age is measured from the earlier of the board's posting date and RoleFinder's first sighting. Dated ads older than the 21-day freshness limit leave search unless the board re-dates them. SAP SuccessFactors and Gupy ads carry no board posting date (51,225 undated open roles overall), so their age counts days since RoleFinder first saw them (most were first indexed on 3 November 2026), not how long the employer has kept the job up.
- **Retention window and partial reads:** Closed listings are kept for 30 days after last sighting, so reposts after a longer gap are missed. On very large boards where only the newest roles are read, an ad can be marked closed while still visible on the board.
- **Not a fake-job detector:** A repost share is not a count of fake ("ghost") jobs. Roles stay open or come back for legitimate reasons: year-round continuous hiring (care work, drivers, nurses, retail staff), multi-seat openings under one ad, slow hiring, or a genuine second opening after the first hire. RoleFinder never labels an individual listing as fake.
- **Minimum cell size & overlap:** Countries, roles, and sources need at least 100 active roles to appear. A role listed in two countries or matching two role groups counts in each row; totals count each listing once.

## By Source Type

| Source type | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |
|---|---:|---:|---:|---:|---:|
| Employers' own job boards and careers sites | 560,520 | 26,270 | 4.7% | 2.3% | 0.0% |
| Public job boards and employment services | 114,707 | 4,151 | 3.6% | 0.0% | 0.0% |
| **All open roles** | **675,227** | **30,421** | **4.5%** | **1.9%** | **0.0%** |

## By Hiring Platform (ATS & Feeds)

Top 12 platforms and public feeds by open role volume, sorted below by repost rate (the CSV preserves upstream active-volume order).

| Platform / Source | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Oracle Recruiting | 33,757 | 3,383 | 10.0% | 0.0% |
| JobTech (Arbetsförmedlingen) | 26,980 | 2,477 | 9.2% | 0.0% |
| Greenhouse | 52,984 | 4,817 | 9.1% | 0.4% |
| Paylocity | 23,961 | 1,667 | 7.0% | 0.4% |
| Arbeitnow | 11,525 | 673 | 5.8% | 0.0% |
| Workday | 240,702 | 13,562 | 5.6% | 0.3% |
| Eightfold | 11,463 | 349 | 3.0% | 0.0% |
| Bundesagentur für Arbeit | 37,080 | 703 | 1.9% | 0.0% |
| SAP SuccessFactors (+) | 41,799 | 753 | 1.8% | 26.7% |
| EURES (`eures`) | 12,649 | 22 | 0.2% | 0.0% |
| EURES (`eures_more`) | 21,228 | 23 | 0.1% | 0.0% |
| iCIMS (*) | 97,702 | 0 | 0.0% | 0.0% |

`(*)` `iCIMS` listings lack a stable `(company, title, place)` fingerprint key in RoleFinder, so reposts cannot be matched (`0.0%` means unmeasured). `(+)` `SAP SuccessFactors` listings carry no posting date, so `Seen 30+ days` reflects days since RoleFinder first indexed them.

## By Role Group

Top 15 role groups (each with at least 100 open roles), sorted by repost rate.

| Role group | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Care and Social Work | 11,785 | 1,136 | 9.6% | 0.4% |
| Driver | 11,740 | 954 | 8.1% | 2.2% |
| Retail and Hospitality | 51,687 | 3,887 | 7.5% | 0.9% |
| Technician and Trades | 44,377 | 2,945 | 6.6% | 3.2% |
| Healthcare | 57,262 | 3,452 | 6.0% | 0.4% |
| Sales | 52,674 | 3,085 | 5.9% | 2.7% |
| Customer Support | 17,338 | 1,005 | 5.8% | 1.2% |
| Nursing | 32,147 | 1,791 | 5.6% | 0.4% |
| Software Engineer | 17,181 | 731 | 4.3% | 1.6% |
| Finance and Accounting | 33,152 | 1,201 | 3.6% | 1.2% |
| Administrative | 10,032 | 315 | 3.1% | 2.1% |
| Operations and Supply Chain | 17,275 | 472 | 2.7% | 2.1% |
| Project Manager | 11,511 | 310 | 2.7% | 1.6% |
| Marketing | 10,336 | 243 | 2.4% | 1.2% |
| Internship | 21,823 | 403 | 1.8% | 4.2% |

## By Country

Top 15 countries by open role volume (each with at least 100 open roles), sorted by repost rate. A role listed in two countries counts in both.

| Country | Open roles | Reposted | Repost rate | Seen 30+ days |
|---|---:|---:|---:|---:|
| Sweden | 33,943 | 2,521 | 7.4% | 0.1% |
| India | 21,662 | 1,259 | 5.8% | 1.5% |
| United States | 358,173 | 19,298 | 5.4% | 1.5% |
| Mexico | 6,273 | 325 | 5.2% | 3.2% |
| Canada | 23,159 | 1,191 | 5.1% | 3.7% |
| Australia | 6,168 | 195 | 3.2% | 0.8% |
| United Kingdom | 25,022 | 769 | 3.1% | 0.8% |
| Brazil | 13,065 | 353 | 2.7% | 6.9% |
| Singapore | 4,725 | 128 | 2.7% | 4.7% |
| Poland | 5,232 | 137 | 2.6% | 1.7% |
| Netherlands | 5,880 | 149 | 2.5% | 2.1% |
| Germany | 51,423 | 1,014 | 2.0% | 0.7% |
| Spain | 6,510 | 124 | 1.9% | 3.2% |
| France | 19,487 | 241 | 1.2% | 1.2% |
| Belgium | 5,854 | 26 | 0.4% | 2.1% |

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
Source: RoleFinder Ghost Jobs & Reposts dataset (https://jobsdato.com/data/ghost-jobs-and-reposts), week 2026-W49, CC BY 4.0.
```

BibTeX:

```bibtex
@dataset{rolefinder_ghost_jobs_2026_w49,
  author       = {{RoleFinder (UrbanoDX)}},
  title        = {{Ghost Jobs and Reposts: Weekly Open Dataset}},
  year         = {2026},
  version      = {2026-W49},
  publisher    = {RoleFinder},
  url          = {https://jobsdato.com/data/ghost-jobs-and-reposts},
  license      = {CC-BY-4.0}
}
```
