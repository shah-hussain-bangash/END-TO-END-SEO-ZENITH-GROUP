# Search Performance Comparison & Investigation Priorities

**Dubai Property Development · SEO-003 · Reviewed 23 December 2026**

Two supplied Google Search Console exports cover consecutive, nonoverlapping **91-day periods**. Both record the same Web (text-based) search type. No country, device, query or page filter is recorded in either Filters.csv.

## Measured change

| Metric | 23 Jun–21 Sep 2026 | 22 Sep–21 Dec 2026 | Change |
|---|---:|---:|---:|
| Clicks | 757 | 516 | **−241 (−31.8%)** |
| Impressions | 164,764 | 135,445 | **−29,319 (−17.8%)** |
| CTR, calculated from totals | 0.46% | 0.38% | **−0.0785 percentage points** |

CTR is clicks divided by impressions, calculated before rounding. The earlier screenshot displays 165K impressions and 0.5% CTR; its rounded labels are consistent with the exact exported values. The screenshot contains browser/account details and is not republished.

![Derived comparison of clicks and impressions across two equal-length periods](evidence/gsc-comparison-2026-12-23/comparison.svg)

This chart is derived from the CSVs, not a Search Console screenshot. Its two panels use separate scales.

**Finding:** measured search clicks, impressions and CTR decreased in the later period. This is a documented performance decline and investigation case. Equal period length does not control for seasonality, query mix, search changes, competition or website changes. The exports do not establish the cause.

## Matched page observations

| Page | Earlier clicks | Later clicks | Click change | Earlier impressions | Later impressions |
|---|---:|---:|---:|---:|---:|
| Top 50 property developers | 310 | 129 | −181 | 18,980 | 7,790 |
| Homepage | 43 | 25 | −18 | 25,161 | 20,270 |
| Top 20 developers | 23 | 13 | −10 | 3,671 | 7,221 |
| Complete list of developers | 96 | 107 | +11 | 29,517 | 31,143 |
| Contractor list | 27 | 48 | +21 | 2,887 | 6,661 |

[Exact URLs and selected matched values](evidence/gsc-comparison-2026-12-23/selected-page-comparison.csv)

The Top 50 page has the largest negative click change among URLs present in both page exports. Some pages improved while property totals declined. Page-level click differences must not be summed or described as an exact share of the property-level loss because page/property aggregation differs. Missing exported rows are not interpreted as zero.

## Matched query observations

| Query | Earlier clicks | Later clicks | Earlier avg. position | Later avg. position |
|---|---:|---:|---:|---:|
| top 50 real estate developers in dubai | 50 | 50 | 1.44 | 4.16 |
| top 50 developers in dubai | 13 | 12 | 1.66 | 5.38 |
| top 20 developers in uae | 45 | 6 | 2.87 | 6.49 |
| dubai property development | 13 | 5 | 3.06 | 5.71 |

[Selected query evidence, including impressions and CTR](evidence/gsc-comparison-2026-12-23/selected-query-comparison.csv)

Average positions are period aggregates across report conditions. A larger value means a lower average result position for that query; it is not a fixed current rank. These unfiltered query records do not establish which landing page received each query's clicks.

## Page-filtered follow-up · 24 December 2026

[**Inspect the Top 50 developers page investigation →**](top-50-page-investigation.md)

The page-filtered export confirms 310 → 129 clicks and 18,980 → 7,790 impressions. Its largest visible query click loss is for “top 20 developers in uae” (43 → 5). The country/device/query table totals disagree with the page row; the follow-up preserves this limitation rather than allocating the full page loss to a dimension. No completed fix or causal explanation is claimed.

## Investigation plan

| Priority | Evidence-led action | Acceptance evidence | Status |
|---|---|---|---|
| 1 | Inspect the Top 50 page in Search Console: compare queries, countries and devices; check URL indexing/canonical status and dated revisions | Filtered exports, inspection result and change log | Filtered export analyzed; reconciliation, URL Inspection and change log still open; no fix implemented |
| 2 | Investigate the Top 20 page's combination of higher impressions and fewer clicks; inspect intent, query mix and search presentation | Query-to-page comparison and approved content changes | Proposed; not implemented |
| 3 | Review mobile separately: device clicks fell from 316 to 149, versus desktop 439 to 361 | Matched device/page/query reports and current mobile tests | Proposed; not implemented |
| 4 | Study the contractor-list and complete-list pages' gains before reusing any content approach | Verified page comparison and content/revision review | Proposed; not implemented |
| 5 | Measure the next comparable window after any approved changes | Saved export with matching filters and dated changes | Pending future evidence |

No site content, canonical, redirect, sitemap, indexing setting or campaign has been changed by this portfolio analysis.

## Source files and reconciliation

| File | Scope |
|---|---|
| [Earlier daily CSV](evidence/gsc-comparison-2026-12-23/earlier-daily.csv) | All 91 dates |
| [Earlier country CSV](evidence/gsc-comparison-2026-12-23/earlier-countries.csv) | All 194 country rows |
| [Earlier device CSV](evidence/gsc-comparison-2026-12-23/earlier-devices.csv) | Three device rows |
| [Earlier filters](evidence/gsc-comparison-2026-12-23/earlier-filters.csv) | Exact recorded filter values |
| [Later export analysis](search-performance.md) | Original later-period CSV evidence |
| [Comparison source register](evidence/gsc-comparison-2026-12-23/source-register.json) | Source hashes, periods, formulas and scope |

Earlier daily, country and device totals all reconcile to **757 clicks / 164,764 impressions**. Later daily, country and device totals all reconcile to **516 / 135,445**. Earlier page totals are **757 / 175,535**; later page totals are **518 / 146,295**. Neither page impression total substitutes for the property chart.

Both query exports contain 1,000 rows and do not represent all query traffic. Anonymized queries and export limits prevent complete query reconciliation. The original ZIPs and full query tables remain unpublished.

For aggregation and privacy limitations, see [Google's dimension guide](https://support.google.com/webmasters/answer/17011259?hl=en) and [data filtering explanation](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive).

## Portfolio statement

“Analyzed two 91-day Search Console exports for Dubai Property Development, documented a 31.8% click decline, identified the largest decline among matched landing pages, and prepared prioritized follow-up checks with source CSVs and reproducible calculations.”

This statement describes the analysis delivered. It does not claim that recovery, implementation or attributable lead growth has occurred.

[Case-study overview](README.md) · [Evidence still needed](FOLLOW-UP.md)
