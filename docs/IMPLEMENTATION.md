# Implementation and release notes

Prepared 2 December 2026 for `Rynikz/Website_Portfolio`.

## What changed

- Replaced the animated hardware-only introduction with a static iOS / robotics positioning, an existing portrait, and direct work / résumé actions.
- Put projects before the biography, with personal contributions, technologies, team ownership, and prototype stage where supported.
- Added NusaVerse and robotics as featured work, plus BurnBody, Nusakala, Beat, Around, and Mo-Nanya in an expandable Academy section.
- Retained Shroomery, SignBridge, both dashboards, every original certificate, and the existing résumé PDF.
- Replaced embedded PDF viewers with WebP previews rendered from original PDFs and explicit document links. No generated imagery is presented as project evidence.
- Corrected graduation dates and degree wording; added Apple Academy and contextualized AWS / Laskar training.
- Replaced the desktop hamburger drawer with visible navigation and a mobile disclosure with expanded state, Escape handling, and focus return.
- Added category filters with pressed state and a live result count; all content remains usable without JavaScript.
- Fixed the email action, added safe external-link attributes, semantic markup, visible focus, reduced-motion handling, and basic metadata / sitemap / robots / favicon.
- Retained the original navy, cyan, Poppins, and rounded styling. The project-first hierarchy adds scanning clarity; complete PDF viewing now requires opening a link.
- Added a development script and optional `--port` support in the server for preview tooling. The existing `PORT` environment variable and production default remain supported.

## Source-to-page inventory

| Original content | Updated location |
| --- | --- |
| Hero / hardware programming identity | Updated iOS-focused hero; hardware foundation retained in hero, robotics project and About |
| About and profile photograph | Updated About; original portrait promoted to hero |
| Education | Education panel in About; `#education` retained |
| MOBO-EVO leadership and membership | Combined experience entry with separate coordination dates and detailed robotics contribution |
| Laskar AI and AWS re/Start | Experience & training timeline |
| Shroomery and SignBridge | Featured project cards with original document links |
| Two data dashboards | Featured project cards with original documents and rendered previews |
| Four KRI awards | Team-attributed award rows with all four original PDFs |
| Original skills | Contextual toolkit plus additional tools line; Swift / Apple technologies added |
| Ten displayed course certificates | All retained; two additional existing certificate PDFs made reachable |
| Contact and social profiles | Real mailto and existing GitHub / LinkedIn links |
| Original résumé | Same path and original bytes; not rewritten |

## Validation actually completed

- `python scripts/verify_portfolio.py`: passed 29 referenced local files, 17 IDs, anchor destinations, image alternatives, single H1, structured Person metadata, safe new-tab attributes, and original document counts.
- `node --check public/script.js` and `node --check server.js`: passed.
- `git diff --check`: passed.
- Reviewed original and revised desktop appearance in the cloud browser; compared mobile versions in 390px-wide same-origin iframes.
- Measured sideways overflow at actual iframe widths 320, 390, 768, 1440, and 1728: zero in each tested viewport. Iframes used desktop Chromium scrollbars, so usable content widths were 15px smaller than frame widths.
- At 390px, measured visible controls: no controls under 44px wide or high in the tested default state.
- Mobile menu opened, updated `aria-expanded`, and closed with Escape. Filters showed All=6, Apple=1, AI/data=3, systems=2; additional Apple summaries hid in unrelated categories.
- Opened the additional Academy details and confirmed its content. No-JavaScript sandbox frame retained the visible hero, all six cards, and all four navigation links.
- Hero copy comprehension check: no blocking findings; a minor reading-time suggestion remained.
- Hero geometry measured at 390, 1440, and 1728: no critical or serious spacing findings. Optional findings concerned the existing spacing scale and number of text styles. This review was scoped to the hero, not a whole-page accessibility audit.
- Browser logs inspected contained extension metadata errors; those are not attributed to application code. This is not a guarantee that every page state is error-free.

## Verification limits

- No touch-device emulation, Slow 3G throttling, or cache-disabled network test was available through the selected browser APIs; responsive iframe checks are not a physical-device test.
- Independent executor HTTP checks could not connect to the managed preview service's loopback ports. Asset existence checks passed and the browser rendered the preview; do not report the independent HTTP request test as passed.
- No production publication, authenticated Vercel preview, or live-domain verification of this revision has happened. The GitHub CLI and browser were signed out.
- A full assistive-technology audit, external-profile checks, PDF content revalidation, and performance measurements were not performed.

## Content follow-ups

- The existing résumé PDF may contain older details; the download preserves it rather than silently rewriting it.
- Cardia's approved project-bank entry still requires reconciliation of personal scope, dates, and stage. See the PRD before adding public claims.
- Laskar AI’s exact official role title / active training duration and official English certificate titles remain unconfirmed. The page avoids the disputed duration and uses descriptive course labels linked to original documents.

## Publish without changing the domain

The checkout uses branch `feat/evidence-based-portfolio` from original commit `116be3ac8080e8c4412d8fd56753edadf4a74ef4`. No force push, main-branch mutation, DNS update, or hosting migration has been performed. `vercel.json` and the dependency lockfile are unchanged.

Authenticate to GitHub, publish this branch, and review it through the existing Vercel project. Verify that project owns `rynikz-portfolio.vercel.app` and uses this repository and production branch before merging. The repository About panel also lists a different Vercel alias, so do not infer domain ownership from that label alone. Use the existing project rather than creating a new one.
