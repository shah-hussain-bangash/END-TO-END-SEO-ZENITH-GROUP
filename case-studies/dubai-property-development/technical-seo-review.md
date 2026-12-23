# Technical SEO Review & Performance Diagnosis

**Site:** https://dubaipropertydevelopment.com/  
**Scope:** historical homepage PageSpeed reports and a content-structure issue document.  
**Status:** audit evidence documented; implementation and recovery require verification.

## Business problem

A property development website needs readable service content, useful navigation and a reliable mobile experience. The working issue document records concerns about heading hierarchy, long paragraphs, internal links, relevant search language and calls to action. These are historical observations, not a fresh crawl of the live site.

## Documented approach

1. Group content issues by page structure, navigation and conversion journey.
2. Map relevant agent and property-development search terms to useful page content.
3. Inspect mobile and desktop loading separately.
4. Record dates and measured values before attributing any change to implementation.
5. Retest after a documented release and connect results to Search Console reporting.

The source's suggestions about bold or underlined keywords are not treated as ranking requirements. No fixed keyword-density target or ranking guarantee is asserted.

## Historical lab measurements

All four reports test the homepage. Dates below follow the reports' displayed capture date; the detail panel uses PST. Both report sets state **No Data** for real-user experience.

| Capture date | Device | Performance | Accessibility | Best practices | SEO | FCP | LCP | TBT | CLS |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 23 Nov 2025 | Mobile | 67 | 95 | 100 | 85 | 1.4 s | 6.0 s | 0 ms | 0.225 |
| 29 Nov 2025 | Mobile | 49 | 95 | 100 | 85 | 6.4 s | 7.8 s | 0 ms | 0.217 |
| 23 Nov 2025 | Desktop | 94 | 91 | 100 | 85 | 1.1 s | 1.3 s | 10 ms | 0.001 |
| 29 Nov 2025 | Desktop | 94 | 91 | 100 | 85 | 1.1 s | 1.4 s | 0 ms | 0.001 |

The later mobile report has a lower performance score and a longer LCP. Desktop performance stays at 94. These observations do **not** support an improvement claim. Folder names containing “Improvement” are not evidence of chronology or a successful fix.

The reports show Lighthouse 13.0.1. Mobile uses an emulated Moto G Power with slow 4G; desktop uses an emulated desktop with custom throttling. Lab variation and unrecorded site changes prevent causal attribution. Lighthouse SEO scores are not search rankings or a full SEO completion percentage.

## Inspect the actual report pages

| Report | Score page | Metrics page |
|---|---|---|
| 23 Nov mobile | [Page 1](evidence/pagespeed-2025-11-23-mobile-page-1.png) | [Page 2](evidence/pagespeed-2025-11-23-mobile-page-2.png) |
| 29 Nov mobile | [Page 1](evidence/pagespeed-2025-11-29-mobile-page-1.png) | [Page 2](evidence/pagespeed-2025-11-29-mobile-page-2.png) |
| 23 Nov desktop | [Page 1](evidence/pagespeed-2025-11-23-desktop-page-1.png) | [Page 2](evidence/pagespeed-2025-11-23-desktop-page-2.png) |
| 29 Nov desktop | [Page 1](evidence/pagespeed-2025-11-29-desktop-page-1.png) | [Page 2](evidence/pagespeed-2025-11-29-desktop-page-2.png) |

These are rendered excerpts of supplied PDF pages, not recreated dashboard graphics. Only the reviewed first two pages of each PDF are published. Full originals remain unchanged locally.

## Recommended next work

| Priority | Action | Acceptance evidence |
|---|---|---|
| High | Diagnose mobile LCP and initial rendering using a current trace | Same URL/device profile, saved report and trace |
| High | Identify layout-shift elements and reserve image/component space | Dated change plus repeat lab measurements |
| Medium | Validate headings, descriptive links and readable service sections | Before/after page captures and HTML review |
| Medium | Validate CTA journey without inventing conversion uplift | Destination check and dated aggregate event report |

No implementation is marked complete on the strength of a recommendation alone.

[Evidence needed to finish the case](FOLLOW-UP.md) · [Case-study overview](README.md)
