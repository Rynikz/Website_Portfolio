# Wahyu Adji — Portfolio

Evidence-based developer portfolio for **https://rynikz-portfolio.vercel.app/**.

The existing Express + static HTML/CSS/JavaScript stack and Vercel routing are retained. No runtime dependencies were added.

## Run locally

Use the existing dependencies or run `npm ci` when setting up your own checkout, then:

```sh
npm start
```

Open `http://localhost:3000`. `npm run dev -- --port 4173` supports a preview port. Production continues to honor `PORT`.

## Verify

Run `npm test` (Python 3 standard library asset and markup checks) and `npm run check` (JavaScript syntax). No additional test packages are required.

## Documentation

- [Product requirements](docs/PORTFOLIO_PRD.md)
- [Implementation and release notes](docs/IMPLEMENTATION.md)

## Edit content

Update semantic markup in `public/index.html`, design tokens and responsive rules in `public/style.css`, and progressive enhancement in `public/script.js`. Project filters use each card’s `data-category` (`apple`, `ai`, or `systems`). Add new categories to the filter controls when necessary. Expandable content uses native `<details>`.

All original project PDFs, award certificates, course certificates, résumé and portrait remain under `public/images/`. WebP previews were rendered from the existing PDFs, not generated as new project evidence. The résumé download still serves the original PDF; website copy updates do not update that document.

## Publish to the same domain

Deploy through the **existing Vercel project** attached to this repository. Review a branch preview and merge into its existing production branch. Do not create a new Vercel project, change domain settings, or replace `vercel.json`. `robots.txt`, `sitemap.xml`, canonical and social URLs continue to reference `rynikz-portfolio.vercel.app`.

Publication requires authenticated write access. A local preview is not a production deployment.
