# Public reading surface

This Astro extension is a local preview of the public DemClubs reading site. The incumbent root `PRODUCT.md`, `DESIGN.md`, and `.impeccable/design.json` remain the authority for the existing React Bylaws Builder; this note records the implemented website surface without redefining the brand.

## Colors

`src/styles/site.css` reuses civic ink (`#0a2342`), supporting ink (`#40546d`), ledger paper (`#fbfcfe`), blue paper (`#eef4fb`), rules (`#c7d3e0`), action cobalt (`#195fca`), dark action (`#104a9f`), and focus gold (`#f0b429`). Navy anchors the masthead text and footer; cobalt identifies actions; paper bands and hairline rules organize reading. Flat rectangular links and sections have no decorative shadows.

## Typography

The existing Avenir Next / Avenir / Segoe UI / sans-serif stack carries headings, navigation, and reading text. Body text is 17px with 1.65 line height, reduced to 16px below 760px. Public prose uses the sans-serif stack; the incumbent serif bylaws artifact treatment remains specific to the builder. Website display sizes and square actions are surface variants, not replacements for builder tokens.

## Layout

The homepage pairs introductory copy and a captioned historical club photograph, then uses ruled resource rows, a blue-paper community band, and a narrower history passage. Desktop containers stop at 1440px. Reading pages use a 285px contents rail and an article capped at 76ch; the rail narrows to 240px below 1100px. Below 760px the homepage stacks, the rail becomes a native expandable contents control, chapter sublists become one column, and gutters reduce to 1.25rem. Wide tables scroll inside their own containers.

## Components

The shared masthead links to Club Manual, Tech Tools, Resources, and the separate `/bylaws/` builder. Reading navigation includes breadcrumbs, selected contents links, optional expandable page headings, child-page indexes, and previous/next links. A skip link, gold keyboard focus, and reduced-motion handling are implemented. The complete manual route gathers every manual chapter and appendix; print styles remove site navigation and begin chapters on new pages.

## Content boundaries

Source guidance is retained with source-edit dates and a historical-reference notice. Sample bylaws explicitly disclose unavailable Coda annotations and link to the separate drafting workflow. The homepage is new editorial navigation around migrated source material. This extension does not change React builder behavior, introduce a new identity, or authorize publication. Preview pages carry `noindex, nofollow`.

## Evidence and disposition

Checked `src/styles/site.css`, the shared Site layout, Contents component, homepage, dynamic reading route, and complete-manual route against `.impeccable/review/desktop.jpg`, `mobile.jpg`, `manual-desktop.jpg`, and `manual-mobile.jpg`. These are implementation evidence, not an approved design comp. The supplied review disposition is ship for local preview. Mobile table overflow works through scoped scrolling, but its discoverability cue remains optional polish; the screenshot shows clipped columns and a clipped long caption. No brand/system files were refreshed or repaired.


The Bylaws masthead now reuses the 1.65rem, 800-weight, −0.03em-tracked `demclubs.org` wordmark in white on navy, linked to the site root. Its existing translated product subtitle and application controls are retained.
