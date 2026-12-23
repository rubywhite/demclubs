# DemClubs Astro migration preview

Branch: `codex/astro-manual-preview`. This is an isolated checkout of `rubywhite/demclubs`; the reviewed migration is being released to the existing Netlify site.

Use Node **22.24.0** (see `.nvmrc`). From the repository root:

```sh
npm ci
npm run build
npm run preview:site
```

Open **http://127.0.0.1:4322/**. The homepage, complete Club Manual and its print edition, Tech Tools, Resources and existing `/bylaws/` app are served from the assembled `dist/` directory. For Netlify Functions during local testing, run a Netlify Dev session after the build; the simple static preview does not execute serverless functions.

The Astro site is in `website/`. Its Markdown is committed content; building does **not** require Coda, signed source links, the one-time export, or source credentials. Root dependencies use a workspace and one lockfile. `npm run build:bylaws` retains the original build; `npm run build:website` generates `.build/site`; `merge-site.mjs` assembles both outputs. New or edited Markdown does not touch React components.

The original React/Vite development command `npm run dev` remains available. `npm run preview:site` previews the combined production build. The static preview server listens only on loopback.

Read [the full inventory](inventory/README.md), [URL/publication map](inventory/url-publication-map.md), and [source exceptions](inventory/source-exceptions.md) before production publication. Local and non-production builds carry `noindex` and a deny-all robots file. Netlify production builds (`CONTEXT=production`) enable indexing, canonical URLs and the sitemap. Use `SITE_ENV=production npm run build` to verify a production build locally.

The `scripts/migrate-coda.py` and `download-coda-assets.mjs` files are one-time migration helpers. They use private exports outside this repository and are **not** build steps. Keep the full raw Coda export outside this public repository.
