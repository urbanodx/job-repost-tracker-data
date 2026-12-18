#!/usr/bin/env python3
"""Fetch weekly Ghost Jobs & Reposts dataset from jobsdato.com and regenerate
data/ghost-jobs.json, data/ghost-jobs-and-reposts.csv, and README.md.

Zero third-party dependencies (Python 3.11+ standard library only).
"""

from __future__ import annotations

import csv
import datetime as dt
import io
import json
import re
import sys
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
JSON_PATH = DATA_DIR / "ghost-jobs.json"
CSV_PATH = DATA_DIR / "ghost-jobs-and-reposts.csv"
README_PATH = ROOT / "README.md"

BASE_URL = "https://jobsdato.com"
PAGE_URL = f"{BASE_URL}/data/ghost-jobs-and-reposts"
API_URL = f"{BASE_URL}/api/public/ghost-jobs"
CSV_URL = f"{BASE_URL}/data/ghost-jobs-and-reposts.csv"
REPO_URL = "https://github.com/urbanodx/job-repost-tracker-data"
RAW_BASE = "https://raw.githubusercontent.com/urbanodx/job-repost-tracker-data/pro"
CC_BY_URL = "https://creativecommons.org/licenses/by/4.0/"
USER_AGENT = f"urbanodx-job-repost-tracker-data/1.0 (+{REPO_URL})"

REQUEST_TIMEOUT = 30
EXPECTED_CSV_HEADER = [
    "week",
    "table",
    "slug",
    "name",
    "active",
    "open_30",
    "open_60",
    "open_90",
    "reposted",
    "share_open_30",
    "share_open_60",
    "share_open_90",
    "share_reposted",
]


def clean_text(value: str) -> str:
    text = (value or "").strip()
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    return re.sub(r"\s+", " ", text).strip()


def md_escape(value: str) -> str:
    return clean_text(value).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def fmt_int(value: Any) -> str:
    return f"{int(value):,}"


def fmt_pct(value: Any) -> str:
    return f"{float(value):.1f}%"


def parse_generated_date(iso_ts: str) -> str:
    raw = (iso_ts or "").strip()
    if not raw:
        return "unknown date"
    try:
        parsed = dt.datetime.fromisoformat(raw.replace("Z", "+00:00"))
        return f"{parsed.day} {parsed.strftime('%B %Y')}"
    except ValueError:
        return raw


def http_get(url: str, accept: str) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": accept,
        },
        method="GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Unexpected HTTP {resp.status} for {url}")
            return resp.read()
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"HTTP {exc.code} fetching {url}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error fetching {url}: {exc.reason}") from exc


def validate_json(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("JSON root must be an object")
    for key in ("week", "generated_at", "population", "totals", "by_ats", "by_role", "by_country"):
        if key not in payload:
            raise ValueError(f"Missing required JSON key: {key}")
    active = int(payload["totals"].get("active", 0))
    if active <= 0:
        raise ValueError(f"Invalid totals.active count: {active}")
    for table_key in ("by_ats", "by_role", "by_country"):
        rows = payload.get(table_key)
        if not isinstance(rows, list) or not rows:
            raise ValueError(f"Expected non-empty list for {table_key}")
    return payload


def validate_csv(raw_csv: str) -> str:
    normalized = raw_csv.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not normalized:
        raise ValueError("CSV response is empty")
    reader = csv.reader(io.StringIO(normalized))
    rows = list(reader)
    if len(rows) < 2:
        raise ValueError("CSV response has no data rows")
    if rows[0] != EXPECTED_CSV_HEADER:
        raise ValueError(f"Unexpected CSV header: {rows[0]!r}")
    return normalized + "\n"


def format_platform_labels(rows: list[dict[str, Any]]) -> dict[str, str]:
    counts = Counter(clean_text(str(r.get("name", ""))) for r in rows)
    labels: dict[str, str] = {}
    for row in rows:
        slug = str(row["slug"])
        name = clean_text(str(row["name"]))
        if counts[name] > 1:
            labels[slug] = f"{name} (`{slug}`)"
        else:
            labels[slug] = name
    return labels


def sort_by_repost_rate(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(
        rows,
        key=lambda r: (
            -float(r.get("share_reposted", 0.0)),
            -int(r.get("active", 0)),
            str(r.get("slug", "")),
        ),
    )


def find_by_slug(rows: list[dict[str, Any]], slug: str) -> dict[str, Any] | None:
    for row in rows:
        if row.get("slug") == slug:
            return row
    return None


def render_readme(payload: dict[str, Any]) -> str:
    week = clean_text(str(payload["week"]))
    generated_at = clean_text(str(payload["generated_at"]))
    generated_date = parse_generated_date(generated_at)

    pop = payload["population"]
    totals = payload["totals"]
    method = payload.get("method", {})
    by_source_type = payload.get("by_source_type", [])
    by_ats = payload["by_ats"]
    by_role = payload["by_role"]
    by_country = payload["by_country"]
    history = payload.get("history", [])

    repost_gap_days = int(method.get("repost_gap_days", 14))
    closed_kept_days = int(method.get("closed_kept_days", 30))
    freshness_limit_days = int(method.get("freshness_limit_days", 21))
    min_cell = int(method.get("min_cell", 100))

    ats_sorted = sort_by_repost_rate(by_ats)
    ats_labels = format_platform_labels(by_ats)
    roles_sorted = sort_by_repost_rate(by_role)
    countries_sorted = sort_by_repost_rate(by_country)

    icims_row = find_by_slug(by_ats, "icims")
    employer_row = find_by_slug(by_source_type, "employer-boards")
    feed_row = find_by_slug(by_source_type, "job-feeds")

    top_ats_highlights = ", ".join(
        f"{clean_text(str(r['name']))} ({fmt_pct(r['share_reposted'])})"
        for r in [r for r in ats_sorted if r.get("slug") != "icims"][:4]
    )
    top_role_highlights = ", ".join(
        f"{clean_text(str(r['name']))} ({fmt_pct(r['share_reposted'])})"
        for r in roles_sorted[:4]
    )

    icims_clause = (
        f"iCIMS accounts for {fmt_int(icims_row['active'])} open roles in {week} and shows "
        f"`{fmt_pct(icims_row['share_reposted'])}` reposted"
        if icims_row
        else "iCIMS shows `0.0%` reposted"
    )
    source_split_clause = (
        f"{fmt_pct(employer_row['share_reposted'])} on employers' own job boards and careers sites vs "
        f"{fmt_pct(feed_row['share_reposted'])} on public job boards and employment services"
        if employer_row and feed_row
        else "split across employer career sites and public feeds"
    )

    lines: list[str] = [
        "# Job Repost & Ghost Jobs Open Dataset",
        "",
        (
            "A weekly-updated open dataset measuring how often open job ads come back after an "
            "earlier ad at the same employer closed under a different requisition ID, plus how many "
            "listings stay visible past 30, 60, and 90 days. Published by "
            f"[RoleFinder (jobsdato.com)]({PAGE_URL}) under **CC BY 4.0**."
        ),
        "",
        "## Latest Snapshot",
        "",
        f"- **Snapshot week:** `{week}` ({generated_date}, `{generated_at}`)",
        (
            f"- **Active open roles counted:** {fmt_int(totals['active'])} "
            f"({fmt_int(pop['direct'])} from employers' own job boards and careers sites; "
            f"{fmt_int(pop['feeds'])} from public job boards and employment services; "
            f"{fmt_int(pop['undated'])} carry no board posting date)"
        ),
        (
            f"- **Reposted (strict audited rule):** {fmt_pct(totals['share_reposted'])} "
            f"({fmt_int(totals['reposted'])} roles; {source_split_clause})"
        ),
        (
            f"- **Seen 30+ / 60+ / 90+ days:** "
            f"{fmt_pct(totals['share_open_30'])} ({fmt_int(totals['open_30'])}) / "
            f"{fmt_pct(totals['share_open_60'])} ({fmt_int(totals['open_60'])}) / "
            f"{fmt_pct(totals['share_open_90'])} ({fmt_int(totals['open_90'])})"
        ),
        f"- **Highest repost rates by platform:** {top_ats_highlights}",
        f"- **Highest repost rates by role:** {top_role_highlights}",
        f"- **Live interactive page & notes:** [{PAGE_URL}]({PAGE_URL})",
        "",
        "## Files",
        "",
        "- [data/ghost-jobs-and-reposts.csv](data/ghost-jobs-and-reposts.csv): UTF-8 CSV table matching the live RoleFinder export (upstream active-volume row order)",
        "- [data/ghost-jobs.json](data/ghost-jobs.json): structured JSON snapshot including population totals, methodology metadata, and notes",
        "- [scripts/update.py](scripts/update.py): stdlib-only Python updater run automatically every Monday at 07:30 UTC",
        "",
        "## Strict Audited Methodology",
        "",
        (
            "RoleFinder reads employers' own ATS boards (Workday, Greenhouse, Oracle Recruiting, "
            "Paylocity, SAP SuccessFactors, iCIMS, Eightfold, and others), direct careers sites, "
            "and public employment services around the clock. Duplicate copies of the same role "
            "across sources are merged before counting."
        ),
        "",
        "### What counts as a repost",
        "",
        (
            "An active listing counts as **reposted** only when **all four conditions** hold:"
        ),
        "",
        "1. **Same employer, role, and location:** Its normalized `(company, title, place)` fingerprint matches a prior listing.",
        f"2. **At least {repost_gap_days} days apart:** The prior listing was first seen {repost_gap_days} days or more before the current listing.",
        "3. **Closed first:** The prior listing was already gone (last seen before the new listing first appeared). If the earlier ad was still open when the new one appeared, it is treated as a parallel second opening, **not** a repost.",
        "4. **Different requisition / job ID:** The new listing has a different job ID from the closed one. Reopening the same job ID at the same URL, moving the same job ID to a new URL, or mirroring it on a second careers site or feed is **excluded**.",
        "",
        "### Platform caveats you must read before comparing rows",
        "",
        (
            f"- **Why iCIMS shows 0.0% reposted:** {icims_clause} because iCIMS ads (and some "
            "custom careers-site ads) do not carry a stable `(company, title, place)` fingerprint "
            "key in RoleFinder, so they never match closed listings. Treat iCIMS's `0.0%` as "
            "**unmeasured**, not as evidence of zero reposting."
        ),
        (
            f"- **Why 30+ / 60+ / 90+ day shares are low (and shifted after 2026-W49):** Age is "
            "measured from the earlier of the board's posting date and RoleFinder's first sighting. "
            f"Dated ads leave search {freshness_limit_days} days after their posting date, and "
            f"undated ads ({fmt_int(pop['undated'])} open roles in {week}, including SAP "
            f"SuccessFactors and Gupy) leave {freshness_limit_days} days after RoleFinder first "
            "saw them. Any listing still counted at 30+ days had its board posting date moved "
            "forward after RoleFinder first saw it (the board re-dates it). Starting with "
            f"`2026-W50` (7 December 2026), undated roles follow this {freshness_limit_days}-day "
            "cap too; `2026-W49` kept undated roles open longer, so 30+, 60+, and 90+ day shares "
            "are lower from `2026-W50` onward."
        ),
        (
            f"- **Retention window and partial reads:** Closed listings are kept for {closed_kept_days} "
            "days after last sighting, so reposts after a longer gap are missed. On very large "
            "boards where only the newest roles are read, an ad can be marked closed while still "
            "visible on the board."
        ),
        (
            "- **Not a fake-job detector:** A repost share is not a count of fake (\"ghost\") jobs. "
            "Roles stay open or come back for legitimate reasons: year-round continuous hiring "
            "(care work, drivers, nurses, retail staff), multi-seat openings under one ad, slow "
            "hiring, or a genuine second opening after the first hire. RoleFinder never labels an "
            "individual listing as fake."
        ),
        (
            f"- **Minimum cell size & overlap:** Countries, roles, and sources need at least "
            f"{fmt_int(min_cell)} active roles to appear. A role listed in two countries or "
            "matching two role groups counts in each row; totals count each listing once."
        ),
        "",
        "## By Source Type",
        "",
        "| Source type | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |",
        "|---|---:|---:|---:|---:|---:|",
    ]

    for row in by_source_type:
        lines.append(
            f"| {md_escape(str(row['name']))} | {fmt_int(row['active'])} | "
            f"{fmt_int(row['reposted'])} | {fmt_pct(row['share_reposted'])} | "
            f"{fmt_pct(row['share_open_30'])} | {fmt_pct(row['share_open_60'])} |"
        )
    lines.append(
        f"| **All open roles** | **{fmt_int(totals['active'])}** | "
        f"**{fmt_int(totals['reposted'])}** | **{fmt_pct(totals['share_reposted'])}** | "
        f"**{fmt_pct(totals['share_open_30'])}** | **{fmt_pct(totals['share_open_60'])}** |"
    )

    lines.extend(
        [
            "",
            "## By Hiring Platform (ATS & Feeds)",
            "",
            (
                f"Top {len(by_ats)} platforms and public feeds by open role volume, sorted below "
                "by repost rate (the CSV preserves upstream active-volume order)."
            ),
            "",
            "| Platform / Source | Open roles | Reposted | Repost rate | Seen 30+ days |",
            "|---|---:|---:|---:|---:|",
        ]
    )

    for row in ats_sorted:
        slug = str(row["slug"])
        label = ats_labels[slug]
        if slug == "icims" and float(row["share_reposted"]) == 0.0:
            label = f"{label} (*)"
        lines.append(
            f"| {label} | {fmt_int(row['active'])} | {fmt_int(row['reposted'])} | "
            f"{fmt_pct(row['share_reposted'])} | {fmt_pct(row['share_open_30'])} |"
        )

    lines.extend(
        [
            "",
            (
                "`(*)` `iCIMS` listings lack a stable `(company, title, place)` fingerprint key in "
                "RoleFinder, so reposts cannot be matched (`0.0%` means unmeasured)."
            ),
            "",
            "## By Role Group",
            "",
            (
                f"Top {len(by_role)} role groups (each with at least {fmt_int(min_cell)} open roles), "
                "sorted by repost rate."
            ),
            "",
            "| Role group | Open roles | Reposted | Repost rate | Seen 30+ days |",
            "|---|---:|---:|---:|---:|",
        ]
    )

    for row in roles_sorted:
        lines.append(
            f"| {md_escape(str(row['name']))} | {fmt_int(row['active'])} | "
            f"{fmt_int(row['reposted'])} | {fmt_pct(row['share_reposted'])} | "
            f"{fmt_pct(row['share_open_30'])} |"
        )

    lines.extend(
        [
            "",
            "## By Country",
            "",
            (
                f"Top {len(by_country)} countries by open role volume (each with at least "
                f"{fmt_int(min_cell)} open roles), sorted by repost rate. A role listed in two "
                "countries counts in both."
            ),
            "",
            "| Country | Open roles | Reposted | Repost rate | Seen 30+ days |",
            "|---|---:|---:|---:|---:|",
        ]
    )

    for row in countries_sorted:
        lines.append(
            f"| {md_escape(str(row['name']))} | {fmt_int(row['active'])} | "
            f"{fmt_int(row['reposted'])} | {fmt_pct(row['share_reposted'])} | "
            f"{fmt_pct(row['share_open_30'])} |"
        )

    weeks_history = [{"week": week, "totals": totals}] + list(history)
    if len(weeks_history) >= 2:
        week_names = {str(w.get("week") or "") for w in weeks_history}
        hist_note = "All open roles, newest week first."
        if "2026-W49" in week_names and any(w >= "2026-W50" for w in week_names):
            hist_note += (
                f" From `2026-W50` (7 December 2026), undated roles leave search after "
                f"{freshness_limit_days} days too, lowering 30+ day shares compared with `2026-W49`."
            )
        lines.extend(
            [
                "",
                "## Week by Week",
                "",
                hist_note,
                "",
                "| Week | Open roles | Reposted | Repost rate | Seen 30+ days | Seen 60+ days |",
                "|---|---:|---:|---:|---:|---:|",
            ]
        )
        for entry in weeks_history:
            wt = entry.get("totals") or {}
            lines.append(
                f"| `{md_escape(str(entry.get('week') or ''))}` | {fmt_int(wt['active'])} | "
                f"{fmt_int(wt['reposted'])} | {fmt_pct(wt['share_reposted'])} | "
                f"{fmt_pct(wt['share_open_30'])} | {fmt_pct(wt['share_open_60'])} |"
            )

    lines.extend(
        [
            "",
            "## Data Schema",
            "",
            "### `data/ghost-jobs-and-reposts.csv`",
            "",
            "| Column | Type | Description |",
            "|---|---|---|",
            "| `week` | string | ISO week identifier of the snapshot (e.g. `2026-W49`) |",
            "| `table` | string | Grouping slice: `total`, `source_type`, `country`, `role`, or `source` |",
            "| `slug` | string | Stable machine identifier for the row |",
            "| `name` | string | Human-readable label |",
            "| `active` | integer | Active open listings in the snapshot |",
            "| `open_30` | integer | Active listings seen 30 or more days |",
            "| `open_60` | integer | Active listings seen 60 or more days |",
            "| `open_90` | integer | Active listings seen 90 or more days |",
            "| `reposted` | integer | Active listings matching a closed listing 14+ days earlier under another job ID |",
            "| `share_open_30` | float | Percentage of `active` seen 30+ days (1 decimal place) |",
            "| `share_open_60` | float | Percentage of `active` seen 60+ days (1 decimal place) |",
            "| `share_open_90` | float | Percentage of `active` seen 90+ days (1 decimal place) |",
            "| `share_reposted` | float | Percentage of `active` matching the strict repost rule (1 decimal place) |",
            "",
            "## Using the Data",
            "",
            "### Download CSV or JSON directly",
            "",
            "```bash",
            f"curl -sSLO {RAW_BASE}/data/ghost-jobs-and-reposts.csv",
            f"curl -sSLO {RAW_BASE}/data/ghost-jobs.json",
            "```",
            "",
            "### Query with Python (stdlib only)",
            "",
            "```python",
            "import csv, urllib.request",
            "",
            f'url = "{RAW_BASE}/data/ghost-jobs-and-reposts.csv"',
            'lines = urllib.request.urlopen(url).read().decode("utf-8").splitlines()',
            "rows = [r for r in csv.DictReader(lines) if r['table'] == 'source' and r['slug'] != 'icims']",
            "for r in sorted(rows, key=lambda x: -float(x['share_reposted'])):",
            '    print(f"{r[\'name\']:30s} {float(r[\'share_reposted\']):5.1f}%  ({int(r[\'reposted\']):,} / {int(r[\'active\']):,})")',
            "```",
            "",
            "### Query with DuckDB",
            "",
            "```sql",
            "SELECT name, active, reposted, share_reposted",
            f"FROM read_csv_auto('{RAW_BASE}/data/ghost-jobs-and-reposts.csv')",
            "WHERE \"table\" = 'role'",
            "ORDER BY share_reposted DESC;",
            "```",
            "",
            "### Query with jq",
            "",
            "```bash",
            f"curl -sS {RAW_BASE}/data/ghost-jobs.json | \\",
            '  jq -r \'.by_ats | sort_by(-.share_reposted)[] | "\\(.share_reposted)%\\t\\(.reposted)/\\(.active)\\t\\(.name) (\\(.slug))"\'',
            "```",
            "",
            "## Citation & License",
            "",
            (
                "This dataset and repository are licensed under the "
                f"[Creative Commons Attribution 4.0 International (CC BY 4.0)]({CC_BY_URL}) "
                "license (see [LICENSE](LICENSE)). You are free to share, chart, analyze, and "
                "adapt the data for any purpose, including journalism and commercial research, "
                f"with attribution linking to [RoleFinder ({PAGE_URL})]({PAGE_URL})."
            ),
            "",
            "Suggested attribution line:",
            "",
            "```text",
            f"Source: RoleFinder Ghost Jobs & Reposts dataset ({PAGE_URL}), week {week}, CC BY 4.0.",
            "```",
            "",
            "BibTeX:",
            "",
            "```bibtex",
            "@dataset{rolefinder_ghost_jobs_" + week.lower().replace("-", "_") + ",",
            "  author       = {{RoleFinder (UrbanoDX)}},",
            "  title        = {{Ghost Jobs and Reposts: Weekly Open Dataset}},",
            f"  year         = {{{week[:4]}}},",
            f"  version      = {{{week}}},",
            "  publisher    = {RoleFinder},",
            f"  url          = {{{PAGE_URL}}},",
            "  license      = {CC-BY-4.0}",
            "}",
            "```",
            "",
        ]
    )
    rendered = "\n".join(lines)
    if "\u2014" in rendered or "\u2013" in rendered:
        raise ValueError("Rendered README contains disallowed em or en dash")
    return rendered


def main() -> int:
    json_bytes = http_get(API_URL, accept="application/json")
    csv_bytes = http_get(CSV_URL, accept="text/csv,text/plain,*/*")

    payload = validate_json(json.loads(json_bytes.decode("utf-8")))
    csv_text = validate_csv(csv_bytes.decode("utf-8"))

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    JSON_PATH.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    CSV_PATH.write_text(csv_text, encoding="utf-8")
    README_PATH.write_text(render_readme(payload), encoding="utf-8")

    totals = payload["totals"]
    print(
        f"Updated {payload['week']} ({payload['generated_at']}): "
        f"{int(totals['active']):,} active roles, "
        f"{int(totals['reposted']):,} reposted ({float(totals['share_reposted']):.1f}%)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
