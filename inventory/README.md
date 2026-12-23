# DemClubs content and publication inventory

This inventory covers the complete **San Diego Dem Clubs** Coda document and the existing `rubywhite/demclubs` website. It records the reviewed migration and publication decisions. The user has authorized publication of the reviewed editorial site; administrative and held sections remain excluded.

## Coverage

- **74 pages**, including every menu item and descendant.
- **27 pages individually hidden**; **43 effectively hidden** when hidden ancestors are counted.
- **24 tables/views**: 11 base tables and 13 linked views, with **831 exported rows/view rows**. Views repeat rows; this is not a count of unique records. Every exported row count matches the source count.
- **235 unique asset references** across public and administrative content; 30 belong to preview content. **26 assets copied locally** with sizes, types and SHA-256 hashes.
- **116 existing tracked files** inventoried, including static resources, the React application, functions and portable skill files.

## Files

- [URL and publication map](url-publication-map.md): readable disposition for all 74 pages.
- [CSV map](publication-map.csv): sortable page, URL, source visibility, publication status and rationale.
- [JSON map](publication-map.json): stable source IDs and timestamps for migration tracking.
- [Tables and views](table-inventory.json): row counts, column names, calculated fields, layouts, hidden-column counts and view dependencies.
- [Preview asset inventory](asset-inventory.json), [download results](asset-download-status.json), and [editorial external links](link-inventory.json).
- [Existing website inventory](existing-site-inventory.json): retained files and content hashes.
- [Validation results](validation.json).
- [Source exceptions and publication decisions](source-exceptions.md).

The full raw page export, tables, comments, schemas, view filters and asset manifest are stored separately at `/Users/johnloughlin/Documents/GitHub/demclubs-migration-private`. They include administrative data and saved form submissions. They are **not inside this public GitHub repository or the web publish directory**. Only reviewed editorial content is converted to Markdown under `website/src/content/`.

## Publication map

The local preview includes all 26 Club Manual pages (landing page, chapters, appendices and lookup page), the new homepage, 17 Tech Tools pages and two Resources pages. Including Tech Tools and Videos keeps the manual's related guidance local. There are 49 generated Astro HTML pages after adding About, the combined print manual, and 404.

“Preview-public” means included in this local review build. It **does not approve publication of previously hidden material**. The table records source and effective visibility independently.

The remaining 28 source pages are fully inventoried, with proposed URLs and explicit holds: directory field review, maintained calendar feed, hidden archive/editorial review, empty synchronization page, or private administration. No page disappears from the migration map.

## URL plan

| Area | Destination | Treatment |
| --- | --- | --- |
| Homepage | `/` | New Astro homepage; existing public history and contact material under `/about/` |
| Club Manual | `/club-manual/` | Complete editorial manual with nested `/appendices/` |
| Single reading edition | `/club-manual/print/` | All chapters and appendices; browser printing |
| Tech Tools | `/tech-tools/` | Nested conferencing guides |
| Links and videos | `/resources/`, `/resources/videos/` | Editorial source links retained |
| React Bylaws Builder | `/bylaws/` | Existing app, documentation, skill and ZIP paths unchanged |
| Club directory | `/clubs/` | Future public-field-only directory; data withheld from preview |
| Calendar | `/calendar/` | Future maintained public feed; sync/attendee data withheld |
| Historical and hidden pages | `/archive/`, `/help/` | Proposed URLs only, pending editorial review |
| Administration | `/internal/` | Inventory labels only; no public pages or public JSON |

Coda links to migrated pages have been rewritten locally, including formerly URL-only labels. Coda's hosted document cannot be given HTTP redirects by this Netlify site; retiring it will require updating its public landing link or leaving a migration notice. Once production publication is approved, set normal indexing and canonical URLs, apply the reviewed publication map, then deploy through the existing Netlify project. No DNS change is required.

The React SPA fallback is scoped to `/bylaws/*`; the old global homepage fallback is removed so nonexistent Astro URLs return an actual 404. Astro builds separately into `.build/site`; it is merged only after the existing React build, so neither build erases the other's output.


Header update: following the initial byte-identical migration, the user requested the homepage-style white `demclubs.org` wordmark linking to `/`. Only header markup and wordmark styling changed in React. Current built files are recorded in `bylaws-approved-output.json`; the original baseline is retained in the private archive.


Hybrid Meetings integration: `/tech-tools/hybrid-meetings/` now provides a short introduction and three links to the standalone guide at `hybrid.rubywhite.com`. That guide is maintained in `rubywhite/hybrid-meetings`; the original imported article remains in this repository’s Git history. The existing page URL and Tech Tools navigation are retained.
