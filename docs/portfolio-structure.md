# 320-site portfolio structure

GitHub repositories are siblings under one account, not literal nested repositories. The master README and registry provide the hierarchy. Do not use Git submodules unless a future build actually requires them.

## Naming convention
- Master: END-TO-END-SEO-ZENITH-GROUP
- Case study repository names: exact canonical domains (e.g. `zenithdeveloper.com`, `averagerentalyielddubai.com`). The project ID is displayed in the README and authoritative registry, not prefixed to the repository name.
- Project sequence revised at owner request on 16 December 2026: SEO-001 is zenithdeveloper.com and SEO-002 is averagerentalyielddubai.com. Future IDs assigned sequentially; preserve old filenames and original evidence labels where needed.
- Use a stable category field instead of guessing project numbers from an unverified list. Proposed categories: real estate investment, broker/agent services, off-plan, market insights, property management, development/partnership, corporate/other. Categories are classifications, not verified counts.

## Each project repository
```
canonical-domain.com/
  README.md
  docs/
    implementation-log.md
  evidence/
    README.md
    metrics.csv
    screenshots/
  tools/
    audit_site.py
```
Optional: validated redirect inventory, keyword baseline, decision record, change log and test report. Avoid releasing proprietary site source without permission.

## Registration workflow
1. Import confirmed domains using templates/project-intake.csv; normalize to apex preferred host, verify custom domain and project match.
2. Assign unique IDs sequentially in projects/registry.csv.
3. Capture dated baselines on actual authorized Google Search Console accounts; mark access limitations.
4. Create a dedicated repository only when the domain is confirmed. Use the template; add sanitized evidence; link back to master.
5. Publish validated changes; record version and date; do not confuse publication with Google indexing.
6. Verify final links and metrics; update master registry and review outcomes.
7. Start in batches of 10–20 verified sites to preserve evidence quality, avoid profile clutter, and keep each case study meaningful. One strong flagship plus readable index is the reviewer path; add project repositories as they mature.

## Current inventory
The program owner reports 320 websites. This portfolio has two registered projects and 318 slots reserved for a future authoritative domain inventory. The remaining 318 repositories have not been created or claimed complete. No domain should be added by guessing from similar websites.
