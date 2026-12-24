# Top 50 Developers Page | Search Performance Investigation

**Prepared: 24 December 2026 · Source exports: 23 December 2026**  
**Website:** Dubai Property Development · **Registry:** SEO-003  
**Page:** https://dubaipropertydevelopment.com/top-50-property-developers-in-dubai/

## Executive finding

The supplied exact-date, page-filtered Search Console export confirms a **58.4% decline in page clicks** and a **59.0% decline in page impressions** between two consecutive 91-day windows. Overall page CTR is approximately stable. The largest visible query loss is for “top 20 developers in uae,” while the main “top 50 real estate developers in dubai” query stays nearly flat in clicks.

This establishes measured change and investigation priorities. It does not establish the cause, completed remediation, recovered traffic or business impact.

| Page metric | 23 Jun–21 Sep 2026 | 22 Sep–21 Dec 2026 | Change |
|---|---:|---:|---:|
| Clicks | 310 | 129 | −181; **−58.4%** |
| Impressions | 18,980 | 7,790 | −11,190; **−59.0%** |
| CTR displayed in export | 1.63% | 1.66% | Approximately stable |
| Average position | 20.34 | 19.67 | Numerically 0.67 positions better |

A better aggregate average position can coexist with fewer impressions because the query/result mix can change. No causal explanation is inferred from that aggregate.

## Exact scope

Both period labels appear in the CSV metric headers. Filters.csv confirms Web (text-based) search and the exact page URL. The period order in this export is **earlier first, later second**. There is no Chart.csv in the comparison ZIP; page totals below come directly from its single Pages.csv row.

## Query-level observations

| Query | Earlier clicks | Later clicks | Earlier avg. position | Later avg. position |
|---|---:|---:|---:|---:|
| top 20 developers in uae | 43 | 5 | 1.74 | 4.50 |
| top 20 developers in dubai | 18 | 2 | 1.77 | 5.25 |
| top 50 real estate companies in dubai | 12 | 1 | 6.67 | 7.99 |
| top 20 real estate developers in dubai | 4 | 0 | 1.48 | 8.86 |
| top 50 real estate developers in dubai | 50 | 49 | 1.28 | 2.79 |
| top 50 developers in dubai | 13 | 12 | 1.21 | 2.18 |

[Inspect selected query records](evidence/top-50-page-comparison-2026-12-23/selected-queries.csv)

These rows are filtered to this page, unlike the earlier property-wide query examples. The “top 20” queries warrant closer examination of relevance, search presentation and overlap with the separate Top 20 page. **Content overlap is a hypothesis, not a verified diagnosis.**

## Device and country observations — incomplete totals

| Breakdown row | Earlier clicks | Later clicks |
|---|---:|---:|
| Mobile | 96 | 33 |
| Desktop | 78 | 55 |
| Tablet | 0 | 0 |
| United Arab Emirates | 130 | 77 |
| India | 21 | 7 |
| United Kingdom | 8 | 0 |

Country and device rows are separate dimensions and must not be added together.

### Reconciliation limit

| Table | Earlier clicks | Later clicks | Earlier impressions | Later impressions |
|---|---:|---:|---:|---:|
| Pages: one URL | 310 | 129 | 18,980 | 7,790 |
| Queries: 745 rows | 174 | 88 | 15,288 | 6,773 |
| Countries: 97 rows | 174 | 88 | 15,288 | 6,773 |
| Devices: 3 rows | 174 | 88 | 15,288 | 6,773 |

The dimension tables agree with each other but do **not** reconcile with the page row. Query omissions are documented in Search Console, but they do not by themselves establish the cause of this country/device discrepancy. No definitive explanation is available from the supplied files.

The recent-period standalone export also reports 129 clicks in its page row and 88 in the country/device tables. Thus, the discrepancy is not resolved by reading that export.

Treat dimension findings as the supplied **incomplete breakdown**, not a full allocation of the page's 181-click loss. Do not impute the difference, scale the rows or assign the full loss to mobile or UAE traffic.

## Live public follow-up · 24 December 2026

[Inspect the current public page review](live-page-review.md). HTTP status, declared canonical, HTML indexing directives and sampled sitemap inclusion were checked. Developer inventory inconsistencies and responsive guide copies are documented for review. Google-selected canonical, rendered visibility, the cause of the historical decline and recovery are still unverified.

## Prioritized next checks

| Priority | Check | Evidence to retain | Status |
|---|---|---|---|
| 1 | Confirm the page and dimension totals in the live report with the exact dates and filters | Sanitized totals and filter captures; refreshed exports if needed | Not checked |
| 2 | Inspect indexing, Google-selected canonical and dated revisions for this URL | URL Inspection result and revision/change log | Not checked |
| 3 | Compare “top 20” query relevance and destination overlap with the separate Top 20 page | Query-to-page records and content review | Not checked |
| 4 | Check mobile presentation, rendering and current loading behavior | Current mobile tests and page screenshots | Not checked |
| 5 | Make only evidence-supported changes, then monitor a comparable window | Approved change record and follow-up export | Not implemented |

No live website setting, article, canonical, redirect, sitemap or campaign was changed by this analysis.

## Source evidence

- [Page comparison](evidence/top-50-page-comparison-2026-12-23/page.csv)
- [Device comparison](evidence/top-50-page-comparison-2026-12-23/devices.csv)
- [Country comparison](evidence/top-50-page-comparison-2026-12-23/countries.csv)
- [Filters](evidence/top-50-page-comparison-2026-12-23/filters.csv)
- [Source hashes and publication scope](evidence/top-50-page-comparison-2026-12-23/source-register.json)

Calculations: (129 − 310) ÷ 310 × 100 = −58.387%; (7,790 − 18,980) ÷ 18,980 × 100 = −58.957%. Percent changes shown above are rounded to one decimal place.

[Original property-level comparison](search-comparison.md) · [Case-study overview](README.md)
