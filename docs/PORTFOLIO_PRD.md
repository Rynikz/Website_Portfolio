# Product Requirements Document — Wahyu Adji Portfolio

Version: 1.0 · 2 December 2026  
Owner: Wahyu Adji Agus Saputra  
Product: Personal portfolio landing page  
Production URL: https://rynikz-portfolio.vercel.app/  
Repository: https://github.com/Rynikz/Website_Portfolio  
Implementation branch: `feat/evidence-based-portfolio`

## 1. Purpose

Help recruiters and technical hiring teams understand what Wahyu can build, how he approaches implementation, and what he personally contributed. Lead with Apple platform development while retaining the machine learning, IoT, and robotics experience that explains his technical foundation.

The writing must demonstrate experience through tools, methods, ownership, and available artifacts. Replace statements such as “passionate about AI” with specifics such as “collected hand-sign training images and developed recognition components using CNN and MobileNetV2.”

## 2. Problem with the existing site

- The hero emphasizes hardware programming and rotates through job labels; the actual role is partly blank while the typing animation runs.
- Education still says 2021–Present and the biography describes an active university student. The approved dates are 2021–2025, degree S.Pd., GPA 3.69/4.00.
- Apple Developer Academy and its Apple platform projects are absent.
- Project copy describes product capabilities without reliably separating Wahyu’s contribution from team work.
- Multiple embedded PDFs make cards heavy, difficult to scan, and awkward on phones. Original documents should remain available as links.
- Navigation is hidden behind a hamburger even on desktop. The mobile drawer lacks explicit expanded state and Escape handling.
- The contact email points to `#`, so it does not open an email client.
- Page metadata lacks a canonical URL, useful search description, structured data, and social sharing information.

## 3. Audience and visitor tasks

| Audience | Main question | Evidence needed | Next step |
| --- | --- | --- | --- |
| Recruiter for junior or internship developer roles | Is this person relevant to the role? | Clear positioning, skills tied to work, education and learning history | Download résumé or contact |
| iOS / software hiring manager | What did he personally implement? | ARKit image tracking, RealityKit entities, audio integration, Core Motion, project stage | Read contribution and implementation details |
| AI / embedded technical interviewer | Can he explain the engineering behind his work? | Training data collection, CNN/MobileNetV2, STM32, PID and UART | Open artifacts or start a conversation |
| Potential collaborator | What does he enjoy building and how does he work? | Ownership and team responsibilities, examples across disciplines | Email or LinkedIn |

## 4. Positioning and writing

Primary positioning: “iOS developer. A robotics foundation.”

Supporting statement: “I build Apple experiences, train computer vision models, and connect hardware with software. My tools include Swift, Python, and C++.”

Use English throughout the landing page. Write in a warm, direct first-person voice. Avoid unsupported proficiency ratings, inflated job titles, invented metrics, and claims of production deployment. The Academy is a learning program, not employment by Apple. Awards belong to the robotics team.

A static headline is intentional: the visitor should understand the positioning immediately, including without JavaScript or motion.

## 5. Scope

### Included in this release

- Update the existing static landing page in its existing Express repository.
- Keep the current dark navy, cyan accent, Poppins typography, rounded cards, portrait, and original document assets.
- Introduce an accessible desktop navigation and expandable mobile navigation.
- Put project evidence directly after the hero.
- Add Apple Academy contributions; correct education and experience wording.
- Provide category filtering, native expandable details, résumé download, real contact links, certificate links, and basic SEO.
- Keep existing section anchors for about, education, experience, projects, awards, skills, certifications, and contact.
- Preserve the existing Vercel configuration, repository origin, and production domain.

### Outside this release

- A hosting migration, new domain, or new Higgsfield-hosted copy of the portfolio.
- Blog, CMS, login, contact-form backend, analytics tracking, or paid media generation.
- New résumé authoring: preserve the existing PDF; updating that document is a separate content task.
- New numerical claims about model accuracy, adoption, latency, yields, or user outcomes.
- Core ML and MVVM claims: these were examples of writing style, not confirmed implementation evidence.

## 6. Information architecture

| Section | Content and behavior | Purpose |
| --- | --- | --- |
| Navigation | Name wordmark; Work, About, Experience, Let’s talk | Reach the main visitor tasks |
| Hero | Name, role, methods, portrait, Explore my work, Download résumé | Establish relevance immediately |
| Selected work | Six project cards with context, contribution, technologies, artifact links | Show engineering evidence |
| More Apple Academy work | Expandable BurnBody, Nusakala, Beat, Around and Mo-Nanya summaries | Preserve breadth without crowding the first project view |
| About + Education | Evidence-based biography, S.Pd., 2021–2025, GPA 3.69/4.00 | Explain background accurately |
| Experience & training | Academy, Laskar AI, AWS re/Start, MOBO-EVO | Make learning and organizational context clear |
| Technical toolkit | Apple, ML/data, embedded tools, linked to project section | Connect skills to applications |
| Honors & awards | Four KRI team results with original certificates | Support the robotics experience |
| Course credentials | Four visible credentials; remaining originals in an expandable list | Keep documents accessible without iframe loading |
| Contact + Footer | Mailto email, LinkedIn, GitHub, current year, back to top | Provide a clear next step |

## 7. Content evidence and ownership

Sources: approved `base_cv_knowledge.md` and `project_experience_bank.md` dated 28 November 2026; current repository HTML and original PDF assets; the user’s subsequent requests for method-based writing.

| Project | Allowed personal contribution | Stage / ownership | Evidence |
| --- | --- | --- | --- |
| NusaVerse | ARKit image tracking, RealityKit entity management, AVFoundation audio | Team proof of concept; 3D assets by a teammate | Approved project bank |
| SignBridge | Training-image collection, recognition components using CNN/MobileNetV2, backend | Team, Laskar AI | Approved project bank + existing project PDF |
| Shroomery | Entire monitoring and environmental automation project | Independent | User confirmation + existing project PDF |
| Robotics | STM32 programming, omnidirectional motion, PID control, UART; coordination and mentoring | University team, 2021–2024; coordinator 2022–2023 | Approved project bank + team award PDFs |
| Data science dashboard | Google Looker Studio visualization and exploration | Dashboard project | Approved project bank + original PDF |
| Academic performance dashboard | Google Looker Studio academic data visualization | Dashboard project | Approved project bank + original PDF |
| BurnBody | Frontend proof of concept and exercise repetition experiments with Core Motion | Proof of concept | Approved project bank |
| Nusakala | iPadOS proof of concept / frontend, map, timeline, storytelling | MVP | Approved project bank |
| Beat | UI/UX and content organization from published CPR guidance | Design contribution | Approved project bank |
| Around / Mo-Nanya | User research and concept definition | Concepts | Approved project bank |

Cardia is intentionally listed as a content follow-up, rather than adding unsupported project ownership to the public implementation. The approved project bank marks its individual role, release stage, project dates, and relation to Nusakala as unresolved. A future card can use the existing ECG / offline feedback discussions after those details are reconciled. This does not block the rest of the portfolio update.

Do not infer the SignBridge backend framework from general Node.js knowledge. Do not advertise AWS Certified Cloud Practitioner: the supported credential is AWS re/Start Graduate. Laskar dates use the recorded February–September 2025 range without calling it a fixed six-month program. Course link labels are descriptive English labels; the original PDF is authoritative for certificate titles and dates.

## 8. Functional requirements

| ID | Priority | Requirement | Acceptance criterion |
| --- | --- | --- | --- |
| FR-01 | P0 | Preserve site identity | No changes to Vercel project, domain, origin, or DNS; canonical remains the existing domain |
| FR-02 | P0 | Render content without JS | Hero, projects, original documents and all main navigation destinations exist in initial HTML |
| FR-03 | P0 | Navigate on mobile | Button exposes `aria-expanded`, toggles links, closes on destination click / outside click / Escape; Escape returns focus |
| FR-04 | P0 | Filter work | All = 6 cards; Apple = 1; AI/data = 3; IoT/robotics = 2; selected button state and live count agree |
| FR-05 | P0 | Preserve Apple detail context | Additional Academy work remains available in All / Apple filters and hides in unrelated categories |
| FR-06 | P0 | Explore implementation | Native details/summary opens by keyboard and pointer; content remains in HTML |
| FR-07 | P0 | Access documents | All project, award, credential, and résumé paths resolve; new-tab links use `noopener noreferrer` |
| FR-08 | P0 | Contact | Email uses `mailto:`; GitHub and LinkedIn point to verified existing profile URLs |
| FR-09 | P1 | Search and sharing | Unique title, description, canonical, Person JSON-LD, OG and Twitter metadata, robots and sitemap |
| FR-10 | P1 | Responsive content | No horizontal overflow at 320, 390, 768, 1440 and 1728 CSS pixels; readable images and wrapping tags |

## 9. Visual and accessibility requirements

Retain navy `#0a0f1d`, cyan `#00ddff`, secondary blue `#38bdf8`, body text `#cbd5e1`, Poppins with system sans-serif fallback, 12px card corners, and 5px buttons. Use a split hero on desktop and a stacked hero on mobile. Use original screenshots extracted from project PDFs; no fabricated product screenshots. NusaVerse and robotics use clearly typographic covers because matching screenshots were not supplied.

Body copy is 16px at the default browser size. Use semantic headings, descriptive image alternatives, a skip link, visible keyboard focus, 44px minimum control heights, and adequate color contrast. Never hide core content until a scroll animation fires. Honor reduced motion. Expandable sections use native controls rather than custom modal dialogs. Mobile navigation is a non-modal disclosure; it does not trap focus.

Trade-off: retaining the existing palette and stack preserves recognition and simplifies deployment; it limits a full visual rebrand. Project-first organization and click-to-open documents improve scanning and initial page weight; reading a complete PDF requires a separate action. These choices fit a recruiter-oriented landing page and the fixed-domain requirement.

## 10. Technical implementation

Keep HTML/CSS/vanilla JavaScript in `public/`, served by the current Express app. Add no runtime dependencies and keep `package-lock.json` intact. Preserve `vercel.json` and its server entry point. The preview command may supply `--port`; production still uses `PORT` or the existing default.

Assets: keep every existing PDF and the portrait; add four WebP first-page previews. The page must not preload all PDFs through iframes. Filter and menu scripts progressively enhance an otherwise usable page. No secrets, trackers, forms, or third-party runtime JavaScript are introduced. The existing Google Fonts provider remains an optional styling request with a font fallback.

## 11. Success criteria

Release acceptance, not measured business outcomes:

- A visitor can identify Wahyu’s positioning and open a relevant project within two actions.
- Every featured project names his contribution and its methods without attributing all team work to him.
- Every local link and image resolves; the contact action is usable.
- Desktop and mobile browser checks reveal no sideways clipping or JavaScript errors in the tested states.
- The current public domain remains unchanged after publication.

Potential later measurement: résumé downloads, contact clicks, and project-detail engagement. Analytics is not installed in this release, so no conversion improvement is claimed.

## 12. Publication and rollback

1. Review this branch and its change log; run the documented verification checks.
2. Confirm the existing Vercel project is connected to `Rynikz/Website_Portfolio`, production branch `main`, and owns `rynikz-portfolio.vercel.app`.
3. Push this branch and open a pull request once authenticated GitHub write access is available.
4. Review Vercel’s branch preview before merging; do not create or rename a Vercel project.
5. Merge the approved change into the existing production branch and verify the original domain, key navigation, downloads, and contact action.
6. If deployment fails, revert the change commit through Git and let the same Vercel project redeploy. No DNS change is needed.

At preparation time, the public source and deployed page were accessible, but the CLI and browser were signed out of GitHub. No push or production deployment should be reported until authenticated writes and the actual deployment are confirmed.
