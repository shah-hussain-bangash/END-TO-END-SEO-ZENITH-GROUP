# Google Search Performance | Dubai Property Development

**Shah Hussain Bangash · Zenith Group work portfolio**  
**Source:** supplied Google Search Console CSV export dated 23 December 2026  
**Data period:** 22 September–21 December 2026 inclusive, **91 daily records**  
**Search type:** Web (text-based) · **Date filter:** Last 3 months

## Comparison evidence now available

[**Inspect the two-period comparison and investigation plan →**](search-comparison.md)

The earlier 91-day period recorded 757 clicks and 164,764 impressions. This report's later period recorded 516 and 135,445: **clicks decreased 31.8%; impressions decreased 17.8%**. This report retains the later-period baseline and original scope below.

## Evidence-backed search baseline

| Metric | Value | Method |
|---|---:|---|
| Google Search clicks | **516** | Sum of daily Clicks |
| Google Search impressions | **135,445** | Sum of daily Impressions |
| Overall CTR | **0.38%** | 516 ÷ 135,445 × 100; rounded |
| UAE clicks | **285** | Countries.csv, UAE row |
| UAE impressions | **109,173** | Countries.csv, UAE row |
| Exported page rows | **239** | Pages.csv row count; not indexed-page count |
| Exported query rows | **1,000** | Queries.csv row count; not all searches |

Clicks are search-result clicks, not unique visitors, sessions, leads or sales. This is an observed baseline for the period, not an attributed improvement claim.

![Derived monthly search-click chart, with partial months labelled](evidence/gsc-2026-12-23/monthly-clicks.svg)

The chart is derived from the CSV; it is not a Search Console screenshot. September and December cover partial months, so the bar totals are not like-for-like monthly comparisons.

## Inspect the evidence

| File | Published scope |
|---|---|
| [Daily search performance](evidence/gsc-2026-12-23/daily.csv) | All 91 exported dates |
| [Device performance](evidence/gsc-2026-12-23/devices.csv) | Desktop, mobile and tablet |
| [Country performance](evidence/gsc-2026-12-23/countries.csv) | All 179 exported country rows |
| [Export filters](evidence/gsc-2026-12-23/filters.csv) | Original filter values |
| [Selected commercial queries](evidence/gsc-2026-12-23/selected-queries.csv) | First 20 query rows |
| [Selected landing pages](evidence/gsc-2026-12-23/selected-pages.csv) | First 9 page rows |
| [Source register](evidence/gsc-2026-12-23/source-register.json) | Source hashes, counts, scope and reconciliation |

The original ZIP remains in the owner's saved files. Full query details and the original ZIP are not republished. No account identity, customer contact data or credentials are included.

## Leading pages in the export

| Page | Clicks | Impressions | CTR | Average position |
|---|---:|---:|---:|---:|
| [Top 50 property developers](https://dubaipropertydevelopment.com/top-50-property-developers-in-dubai/) | 129 | 7,790 | 1.66% | 19.67 |
| [Complete list of developers](https://dubaipropertydevelopment.com/complete-list-of-developers-in-dubai/) | 107 | 31,143 | 0.34% | 42.47 |
| [Damac PDF](https://dubaipropertydevelopment.com/wp-content/uploads/2025/10/Damac.pdf) | 54 | 2,095 | 2.58% | 10.54 |
| [Contractor list](https://dubaipropertydevelopment.com/list-of-contractor/) | 48 | 6,661 | 0.72% | 29.38 |
| [Homepage](https://dubaipropertydevelopment.com/) | 25 | 20,270 | 0.12% | 32.77 |

PDF destinations are identified as PDFs rather than described as blog articles. These rows demonstrate search visibility for the listed URLs; they do not establish sole authorship or conversions.

## Example query evidence

| Query | Clicks | Impressions | CTR | Average position |
|---|---:|---:|---:|---:|
| top 50 real estate developers in dubai | 50 | 446 | 11.21% | 4.16 |
| top 50 developers in dubai | 12 | 109 | 11.01% | 5.38 |
| top 20 developers in uae | 6 | 591 | 1.02% | 6.49 |
| dubai property development | 5 | 615 | 0.81% | 5.71 |

Average position is a period aggregate within the exported report scope, not a fixed current rank. These query records do not validate every number in the separate manual workbook dated March 2026. Query-to-page pairing would require a filtered export.

## Reconciliation and interpretation

| Export dimension | Rows | Click sum | Impression sum |
|---|---:|---:|---:|
| Dates / chart | 91 | 516 | 135,445 |
| Countries | 179 | 516 | 135,445 |
| Devices | 3 | 516 | 135,445 |
| Pages | 239 | 518 | 146,295 |
| Queries | 1,000 | 161 | 100,023 |

Daily, country and device totals reconcile exactly. Page data is aggregated by page rather than property; it must not replace the chart totals. Query tables omit anonymized queries and may be limited, so their row sums do not represent all property traffic. The supplied data does not identify how much of the query gap comes from each cause.

Google's explanations: [dimensions and grouping](https://support.google.com/webmasters/answer/17011259?hl=en), [data discrepancies](https://support.google.com/webmasters/answer/17010575?hl=en), [filtering and limits](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive).

No sitewide average position is asserted from this export: a summary card was not supplied, and daily position values are rounded. CTR is computed from summed clicks and impressions, not an average of daily percentages.

## What to do next

1. Inspect the complete-list page and homepage query intent before changing titles, introductions or internal links. Their low CTR alone does not diagnose the cause.
2. Record each implemented change, date and affected URL.
3. Export a comparable period with the same filters and review page/query performance separately.
4. Connect aggregate conversion events to landing pages before claiming lead or business impact.

**Portfolio-ready statement:** “Documented Google Search performance for Dubai Property Development: 516 clicks and 135,445 impressions across 22 September–21 December 2026, with page, query, device and country reporting supported by a supplied Search Console export.”

[Case-study overview](README.md) · [Remaining evidence](FOLLOW-UP.md)
