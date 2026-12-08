# Apple-inspired AI Portfolio Implementation Plan

Goal: Redesign the existing Vercel portfolio in white and black, centered on AI, ML, and data evidence.

Architecture: Retain Express and progressive HTML/CSS/JavaScript. Add three static case-study routes, original optimized logos, a new homepage hierarchy and shared responsive styles. Preserve original evidence documents and contact links.

Spec: The user's December 8 brief and three project accounts. Better Design Apple tokens inform system typography, neutral surfaces, shape and spacing; black actions replace blue as requested. Higgsfield generation was attempted but requires a paid plan. No generated asset or fake demo is included.

Constraints: Kardia's classifier remains future work; no clinical validation or measured learning outcomes. Nusakala's responses remain inconsistent; four chatbot implementations were attempted solo within the AI scope. NusaVerse is an AR proof of concept; 3D assets and design are team contributions. AppDemoNusaVerse.mp4 was unavailable. Preserve original logo colors.

Review focus: direct case-study routes; mobile overflow; keyboard menu and Escape; no-JS stories and navigation; reduced motion; factual ownership and model limits; original PDFs reachable.

## Tasks
- [ ] Extend verifier across all four pages and cross-page anchors; confirm failure before implementation.
- [ ] Optimize logos, redesign homepage/About and shared styles, add three full case studies.
- [ ] Verify local references, routes, metadata, desktop/mobile renders, navigation, copy, spacing and independent review.
- [ ] Publish to the existing GitHub/Vercel project and verify production.

## Progress
Baseline npm test passed: 29 assets, 17 anchors. Production base f6aed07. Isolated feature branch feat/apple-ai-portfolio.
Decision: retain the existing framework and Vercel project to avoid an unnecessary migration for a content redesign.

Independent source review: no critical findings. Fixed invisible focus indicators in the dark contact section with white outlines, and moved the hero's stacked layout breakpoint to1200px to avoid narrow-desktop overlap. Runtime routes and original document probes returned200.

Rendered preview: home and all three case studies observed at390,1440,1728px; no horizontal overflow or failed loaded images. Home also visually checked at1101px. Mobile menu open/Escape works. Better Design's first geometry pass flagged undersized text-link targets, which were enlarged to44px, and inconsistent small text sizes, which were consolidated. Removed logo drop shadows and aligned walkthrough text rows. A typography heuristic also treats editorial title, supporting copy and metadata as crowding; visual hierarchy was reviewed in screenshots.

No touch-device emulation, Slow3G run or physical-device testing is claimed: the browser exposes desktop controls; narrow layouts were rendered in a preview iframe. The temporary review harness will be removed before production.

Final responsive run: all4pages at390,1101,1120,1440,1728px passed with0overflow and0brokenimages. Keyboard focus on Contact email visibly computes to solid white3px. Final geometry review showed a conservative desktop hero text/artwork overlap, fixed with an explicit540px copy width and unrotated artwork atdesktop. Disclosure hit areas are44px.
Automated review's remaining cross-section control-height comparison groups unrelated certificate rows, disclosures and email links; their intentional independent sizes were retained, with explicit group metadata. Moderate token/baseline suggestions are visual preferences; no functional blockers were identified in screenshots.
