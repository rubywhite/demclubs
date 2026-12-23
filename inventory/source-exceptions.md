# Source exceptions and publication decisions

## Missing or unavailable source material

| Item | Observed result | Preview treatment |
| --- | --- | --- |
| Effective Club Endorsement Practices — Craig Roberts, 2017 PDF | Google Drive returned an HTML access/download page instead of file bytes | Source link retained in Downloads; replacement file needed for fully self-contained migration |
| Effective Club Endorsement Practices — accompanying PowerPoint | Same access/download-page result | Source link retained; replacement file needed |
| Permanent Mail Ballot PDF in Links | Source returned HTTP 404 | Original reference retained for editorial review; replace or remove before production |
| Coda Home cover | Signed URL returned HTTP 403 | Not used; homepage uses the existing site's 2019 meeting image |
| Sample Bylaws annotations | Introductory text refers to comments, but both page and canvas comment reads returned zero threads | Full document prose retained; visible note explains missing annotations. Recover annotations separately if they still exist |

Download outcomes and successful file hashes are recorded in `asset-download-status.json`. Ordinary third-party service, reading, video, and official-source links intentionally remain external.

## Interactive features

- **District Lookups:** the original hidden page contains a Coda form, three saved address submissions, and a custom Pack `GetAssemblyDistrict` formula. The preview links to the [California Legislature's official address lookup](https://findyourrep.legislature.ca.gov/), which accepts a California address and returns Senate and Assembly representatives. No saved address submissions are published. Rebuilding a DemClubs-hosted lookup would be a separate feature, not a Markdown conversion.
- **Quorum and voting tables:** displayed as static snapshots of the original six example rows each, including computed values. The source's “>50%”, “>60%” and “>70%” headings do not consistently agree with strict greater-than thresholds in the example values. Content is retained faithfully; this needs an editorial correction before treating these examples as current guidance.
- **Online Voting comparison:** all six source rows are retained as an HTML table, with original links and notes.
- **Calendar:** synced Google Calendar data is fully inventoried but not frozen into the public preview. Choose and verify a public feed before implementing `/calendar/`.
- **Club directory:** base and filtered views include public club information alongside individual phone/email fields, applicant details, tax identifiers, administrative filing dates and other internal data. Approve a public-field whitelist and an update process before publishing directory pages.
- **News, meetings, newsletters, help and statistics:** exported and mapped; source-hidden content remains held rather than silently treated as public.

## Publication gates

1. Review which formerly hidden editorial chapters and archives should become public. The local preview includes the complete manual for that review; `noindex` is not access control, so it has not been uploaded to a publicly accessible preview.
2. Resolve the two inaccessible endorsement files, broken PDF and missing annotations, or explicitly accept those limitations.
3. Review dated guidance, legal/compliance references, obsolete products/pricing, party rules and the source table discrepancies. This migration preserves source material; it does not independently certify its currency.
4. Decide directory, calendar and administrative publication separately. Full inventory does not mean publishing personal or operational data.
5. The existing project already reports dependency advisories during installation. No broad dependency upgrades or fixes were applied as part of this content migration. Review those before a production release; the Bylaws app's existing output is preserved byte for byte.

## Checks performed

- Existing seven Bylaws engine tests pass.
- All 16 files in `/bylaws/` match the baseline build byte for byte, including bundled assets, documentation, skill files and ZIP.
- Built Astro routes and all local asset/navigation links checked; no source Coda document links or signed blob URLs remain in generated editorial HTML.
- No raw inventory, source tables, or saved form submissions appear in `dist`.
- Homepage and Meetings chapter inspected on desktop and 390px mobile viewport; mobile chapter contents collapse and tables scroll within the document width.
- Existing Bylaws app opened, first-decision workflow entered, and Spanish toggle verified. No personal document was uploaded. Optional AI review was not exercised locally; original Netlify functions and environment behavior remain unchanged.


Header update: following the initial byte-identical migration, the user requested the homepage-style white `demclubs.org` wordmark linking to `/`. Only header markup and wordmark styling changed in React. Current built files are recorded in `bylaws-approved-output.json`; the original baseline is retained in the private archive.
