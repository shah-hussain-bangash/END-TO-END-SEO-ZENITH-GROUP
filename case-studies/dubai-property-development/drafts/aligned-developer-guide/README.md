# Aligned Developer Guide — Review Draft

**Prepared 26 December 2026 · Not deployed to WordPress**

This candidate uses the current 50 directory cards as the working reference. It replaces mismatched legacy profile text with the matching **name, complete description and existing links** from each card. One ordered HTML list serves desktop and mobile through scoped responsive CSS.

| File | Purpose |
|---|---|
| [Review preview](review-preview.html) | Standalone HTML with a visible draft banner; download and open locally |
| [Guide fragment](guide-fragment.html) | Candidate content block for a WordPress HTML widget |
| [Source inventory](source-inventory.json) | The 50 captured names, descriptions and links, plus source hash |
| [Validation result](validation.json) | Structural and source-consistency checks; not browser QA |

GitHub displays HTML source rather than rendering the preview as a live page.

## Implementation scope

- Names and descriptions are reused from the supplied website's current cards; no new company profile facts are invented.
- Existing developer website, brochure/request and enquiry destinations are retained; relative enquiry links are made absolute.
- Developer website labels are inherited from the source. Destinations and facts still need editorial review.
- Scoped CSS affects only the candidate guide. It contains no scripts, tracking, forms, redirects or canonical tags.
- The preview's noindex meta applies only to the standalone review file. **Do not copy the preview document into WordPress**; use only the fragment after review.

## Review and deployment checklist

1. Confirm the inventory and profile facts. The prior “13 same / 37 different” count measures labels and positions, not 37 verified factual errors.
2. Download the preview and inspect at desktop and narrow mobile widths. Browser rendering, CSS integration, links and form behavior have not yet been validated.
3. Retain a WordPress revision/backup and current page captures.
4. In a draft or staging copy, replace only the longer numbered developer-profile section in the desktop/mobile guides. Use one responsive block where the template allows it.
5. Preserve the surrounding buyer guidance, Top 50 cards, navigation, forms and canonical URL. Avoid appending this candidate while leaving the old numbered profiles in place.
6. Check that exactly one guide list is exposed at each viewport, with the intended content and matching profile destinations.
7. Publish only after review, then record the actual revision and before/after evidence. This repository commit is not proof of a live fix.

[Inventory reconciliation](../../developer-inventory-reconciliation.md) · [Case-study overview](../../README.md)

## Visual review status · 26 December 2026

Automated browser access to the isolated localhost preview was denied by the administrator's origin policy. No desktop or mobile rendering check passed or failed: neither was performed. Structural validation remains separate from visual acceptance.

For manual review, download review-preview.html and open it locally. Check a normal desktop window and a narrow viewport around 390 px. Confirm readable text, no horizontal overflow, one profile list, all 50 names in order and usable links. WordPress theme/CSS integration and form behavior still require staging verification. The production website remains unchanged.
