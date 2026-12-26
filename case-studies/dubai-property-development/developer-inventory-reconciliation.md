# Developer Inventory Reconciliation

**Prepared 24 December 2026 · Dubai Property Development · SEO-003**  
**Status: draft editorial inventory and edit checklist. No live changes made.**

## Completed review

All **50 directory cards** were compared with the **50 numbered entries** in each desktop and mobile guide.

| Comparison | Result |
|---|---:|
| Directory cards | 50 |
| Desktop guide entries | 50 |
| Mobile guide entries | 50 |
| Desktop and mobile guide lists | Identical names and order |
| Positions matching the cards, ignoring case | 13 |
| Positions with a different label or entry | 37 |

The last count includes ordinary name variations and entries in different positions. It is **not a count of 37 incorrect developers**. No fuzzy identity matching or legal-entity equivalence was assumed.

[Inspect all 50 rows, names, links and draft decisions](evidence/inventory-2026-12-24/developer-inventory.csv) · [Source and method](evidence/inventory-2026-12-24/source-register.json)

## Proposed working reference

Use the current directory cards' names and order as a **draft reference** for the longer guide, subject to editorial verification. The CSV's proposed_display_name column preserves the current card label. It does not certify that label as the correct legal or official company name.

The website links in the CSV are those labelled “Official website” on the page. They were extracted, not followed or independently verified in this step. The list is not a performance ranking or endorsement.

## Examples requiring different decisions

| Position | Directory card | Current desktop/mobile guide | Review action |
|---|---|---|---|
| 3 | Nakheel | Nakheel Properties | Confirm preferred display label; do not infer different companies |
| 4 | Sobha | Sobha Realty | Confirm preferred display label |
| 18 | Ellington Properties | Revi Real Estate | Reconcile inventory selection and rewrite the related description if changed |
| 21 | Omniyat Group | Oberoi Developers – Dubai Projects | Reconcile inventory selection and matching profile material |
| 32 | Invest Group Overseas | Forum Group | Review order: Invest Group Overseas currently appears at guide position 33 |
| 47 | LEOS Developments | NSHAMA | Resolve selection; Nshama also appears at guide position 25 |

The guide repeats **Nshama / NSHAMA at positions 25 and 47**, ignoring case. Positions 7 and 49 contain two Binghatti-related labels; whether both are intended separate entries needs an editorial decision. No corporate-identity conclusion is made here.

## Complete list of positions with label or entry differences

The right column is a proposed reference label taken from the cards. A name replacement must **not** leave the old company's description, project names or links attached.

| Position | Guide label in both variants | Draft reference label |
|---|---|---|
| 3 | Nakheel Properties | Nakheel |
| 4 | Sobha Realty | Sobha |
| 7 | Binghatti Developers | Binghatti |
| 8 | Danube Properties | Danube |
| 10 | Tiger Group | Tiger |
| 12 | MAG Lifestyle Development | MAG Group |
| 14 | Azizi Developments | Azizi |
| 15 | Deyaar Development | Deyaar Properties |
| 16 | Al Barari Developers | Al Barari |
| 18 | Revi Real Estate | Ellington Properties |
| 21 | Oberoi Developers – Dubai Projects | Omniyat Group |
| 23 | Samana Developers | Samana |
| 24 | Al Futtaim Real Estate | Al-Futtaim Real Estate |
| 27 | Aqua Properties | AQUA Developments |
| 28 | Aces Property Development | Iman Developer |
| 29 | ASAS Holding (Rose Homes Investment) | Al Habtoor Group |
| 30 | SP International Property Developers | Prescott |
| 31 | Plazzo Development Real Estate | Tebyan |
| 32 | Forum Group | Invest Group Overseas |
| 33 | Invest Group Overseas | Time Properties |
| 34 | Luxury Living Investments | LIV Developers |
| 35 | Time Properties | Reportage Properties |
| 36 | Tanmiyat Global Real Estate | Vincitore Realty |
| 37 | ANK Developers | Aldar |
| 38 | Wasl Asset Management Group | Arada |
| 39 | Dar Global | Object 1 |
| 40 | Reportage Properties | Prestige One |
| 41 | IFA Hotels & Resorts | London Gate |
| 42 | Eagle Hills | HMB Homes |
| 43 | Alef Group | The First Group |
| 44 | City Developments | Dubai South |
| 45 | Alta Real Estate | Dubai Investments |
| 46 | Palma Holding | Bloom Holding |
| 47 | NSHAMA | LEOS Developments |
| 48 | Vincitore Real Estate Development | Condor Developers |
| 49 | Binghatti Architects & Developers (Distinct Branding) | Dubai Holding |
| 50 | Passo Developments | Majid Al Futtaim |

## Exact implementation checklist

1. Retain a WordPress revision/backup and dated desktop/mobile captures before editing.
2. Review the 50-row CSV and confirm one intended editorial inventory. Verify company labels and linked project facts against approved, current sources.
3. Reconcile inventory membership and ordering before editing descriptions. Keep simple display-label changes separate from company substitutions.
4. For any substituted entry, replace the **complete relevant profile**: heading, description, project examples, website and brochure links. Do not change only its name.
5. Apply the same confirmed inventory to both dj-wide and dj-phone guide variants if both remain. Alternatively, prepare a single responsive source after checking its design and behavior.
6. Remove accidental repeated labels such as the second Nshama entry only after confirming the intended replacement.
7. Preserve the Top 50 directory's purpose, Top 20 cross-link, forms, navigation and existing canonical URL.
8. Check desktop and mobile rendering, sequence 1–50, link destinations, profile consistency and form behavior.
9. Record the actual revision, publication date and verification results. Do not change the visible article date merely to imply new research.
10. Measure a comparable Search Console period after an actual release. Do not mark traffic recovered on publication alone.

## Acceptance criteria for a completed fix

- One approved 50-entry inventory with no unintended repeated developer entry.
- Cards and guide profiles use the intended matching inventory; any alternate scope or order is clearly labelled.
- Every revised heading has a matching, reviewed description and destination links.
- Desktop and mobile render correctly; relevant content is preserved.
- A dated revision and before/after evidence are retained.
- Live results are distinguished from future search outcomes.

These criteria remain **pending implementation**. This commit completes the internal comparison and draft preparation only.

[Live public review](live-page-review.md) · [Traffic investigation](top-50-page-investigation.md) · [Case-study overview](README.md)

## Responsive content candidate prepared · 26 December 2026

[Review the aligned guide candidate](drafts/aligned-developer-guide/README.md). It uses the current 50 card names, matching descriptions and existing links in one responsive HTML block. A standalone preview and source inventory are included. This is a concrete draft for review, not a completed WordPress change or verified search recovery.
