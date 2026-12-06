# BlueSe7en V2 handoff (Pass 5: creative integration)

This is the single handoff file. It replaces any earlier notes. The repo is public, so it holds no strategy, opportunities or credentials.

- Preview: https://v2-bluese7en-commercial.brianselzer-staging.pages.dev
- Branch: `v2/bluese7en-commercial`
- Implementation commit: `0c0eab0` (the commit that adds this file sits right after it)
- Review board (desktop and mobile, changed sections only): `docs/V2-pass4-review-board.jpg`, also at `/docs/V2-pass4-review-board.jpg` on the preview
- Production is untouched. Nothing here is deployed to brianselzer.com.

## Implemented

- Instrument Serif italic is gone site-wide. The last word of each headline now uses the same display face, with cyan kept on the hero and Lab accents. Inter Tight and the palette are unchanged.
- Section labels (Capabilities, Experience, Engagement and so on) are now sentence-case Inter Tight at 17 to 19px with a short rule. Nav links are Inter Tight 15px. Mono is kept for tags, role labels, credits and the project-specific metadata on the Work page.
- Hero: sub copy as briefed, the "Independent strategy & production practice" descriptor in readable type, capability strip removed, secondary CTA is now View Portfolio (work.html). Brian attribution kept. The portrait is gone. A graphic container (`data-slot="hero-visual"`) is reserved for Marshall's Living System art. It is a quiet panel on desktop and a 16:10 block under the text on mobile. Add `hidden` to remove it if the art is not ready.
- Homepage order: hero, Selected professional experience, What we do, Selected work, Industries and ecosystems, How we work, About Brian, Making the World Playable, Contact.
- Experience strip: monochrome logos recovered from the legacy site (Marvel, Roblox, Olympics, NBA, Microsoft). Visa and The Louvre are text because no logo files exist.
- Selected work: six equal cards, 16:9 media, three columns on desktop, two on tablet, one below 640px. Order: Olympic World, Live at the Louvre, Claire's, Marvel, Ogmento (NBA), Halo. Each links to its case on work.html. The full portfolio page is unchanged in content.
- What we do: same six categories and copy. Card six is now numbered 06 like the rest. Hover and keyboard-focus state (ink background, cyan top rule and number) only on devices that can hover. Touch users see everything without interaction. Cards are not links and do not look like links.
- Industries: a short typographic list, no repeat of the engagement formats. Space is left for small original graphics later.
- How we work: large heading, operating-model copy now carries "Brian leads the work" and the partner language, and the five formats sit in a ruled editorial list (A to E).
- About Brian: its own large heading, existing portrait kept, one lead line and the two bio paragraphs.
- Navigation: Work and View Portfolio go to work.html. Capabilities and About use `index.html#capabilities` and `index.html#about` from every page. Insights goes to insights.html. Discuss a Project and Let's Talk go to contact.html. The mobile menu now closes on Escape (focus returns to the toggle), on outside click and on link click. The current page gets `aria-current`.
- Work page: case cards in the paired rows now stretch to equal height and the "Read the case" rows line up at 768, 1024 and 1280.
- Added `robots.txt` and `sitemap.xml` for production (canonical host brianselzer.com). `lockup-preview.html` and 404 stay noindex and are not in the sitemap.

## Pass 5: creative integration

- Source assets came straight from the Drive folder Marshall shared: Living System hero sphere (PNG, 1536x1024), approved hero design comp, original master logo SVG.
- Hero: the reserved stage now holds the Living System sphere. The black PNG background was converted to true transparency (luminance to alpha, colour preserved) and cropped square, so it sits on the ink background with no box. Files: `img/living-system-sphere-1000.webp` (300 KB) and `-640.webp` (152 KB), served with srcset. The container keeps its `hidden` switch.
- Motion: a slow 18 second drift (under 1 degree of rotation, about 7px of lift) and a 9 second glow breath behind it. On a fine pointer the sphere also shifts up to 7px sideways with the cursor. Everything stops under `prefers-reduced-motion`, and touch devices get the CSS drift only. No JS animation loop, no canvas, no new dependencies.
- Logo: `logo.svg` is byte-identical to the Drive master (same SHA-256). Geometry and type are untouched. The lockup in the comp was not used.
- Comp as reference only: used for the sphere scale and placement, the thin cyan line work and the ink atmosphere. Not carried over from the comp: its headline, its nav labels, its Living System four-up strip and its Lab banner. Copy, section order, navigation and capabilities are exactly as approved in Pass 4.
- Layout: desktop sphere is about 480px, bleeding slightly into the gutter so the headline column keeps its three lines. Tablet 380px, phone 300px under the CTAs.
- Checked at 390, 768, 1024, 1280, 1440 and 1920: no horizontal overflow, headline wrap unchanged, reduced-motion animation confirmed off.
- Production untouched. Nothing pushed to main or v4-production.

Open from Pass 5: the sphere PNG is 1536 wide, so it is crisp to about 600px on 1x screens and slightly soft on very large retina displays. If Marshall has a vector or a 3000px source, drop it in and I will regenerate the WebP files. The existing Marshall prompt above is superseded: hero art question is answered.

## QA run

Tested with headless Chrome against the built files at 390, 430, 768, 1024, 1280 and 1440.

- No horizontal overflow on any of the nine pages at any of the six widths.
- All internal links and anchors resolve. (The 404 page uses root-absolute links, which only resolve on a real server.)
- Keyboard: skip link, nav, hero CTAs and work cards take focus in a sensible order with a visible cyan outline. Capability cards are not tab stops because they are not interactive, so their focus state only appears if something inside them is focused.
- Menu at 390: opens, closes on Escape, link click scrolls to `#capabilities` and closes it, browser Back returns to the page.
- Reduced motion: smooth scroll, card transitions and image zoom all switch off.
- Contrast: body text on bone 7.1:1, muted text on ink 7.5:1, cyan on ink 9.8:1, cyan label on bone 5.2:1.
- Contact routes: three mailto links go to brian@brianselzer.com with subjects, Calendly is calendly.com/brian-selzer/30min, Signals subscribe posts to the Substack subscribe URL. Their links are correct in the markup. I could not open third-party sites from the build environment, so Calendly and Substack page load were not exercised.
- Share metadata: og:image points to `img/og-bluese7en.jpg` (a text card, file present), twitter card is summary_large_image. Social platforms cache these, so a real share test needs the production URL.

## Deviations from the brief

- Claire's is on the homepage showcase because the brief said to include it where approved. I have no confirmation of that approval.
- The legacy "Trusted by" logos (Apple, Google, Nike, Pepsi, PlayStation, Red Bull, Universal) are not used. Those relationships were not direct client work.
- Mono is still used for the credit lines under the work showcase and on Work page case tags. Those are metadata.

## Open decisions and blockers

1. Brian approves or rejects each logo in the experience strip, and supplies Visa and Louvre marks if he wants them. Permission to show Marvel, Roblox, Olympics, NBA and Microsoft marks is not documented anywhere I can see.
2. Brian confirms Claire's belongs on the homepage.
3. Halo: the artwork reads Halo 4 and the copy now says "Halo: King of the Hill" only. Brian confirms the title and credit.
4. Role wording on every card (partner role through EverGame Media, Co-producer, Executive producer, Co-founder and President, Designer and developer) needs Brian's sign-off.
5. Hero art: delivered and integrated in Pass 5. Only a higher-resolution source is optional.
6. Production indexing. Staging is noindex through `_headers`, which only Cloudflare Pages reads. GitHub Pages ignores that file, so merging this branch to main publishes an indexable site with no extra step. If Brian wants to hold indexing back at launch, add a `noindex` meta tag instead.
7. Analytics: nothing is loaded. Events are pushed to `dataLayer` only. No provider ID has been invented. This does not block launch.
8. Domain: decided. brianselzer.com is the canonical production host and bluese7en.com redirects to it. No migration or second site for launch. Checked in a browser on Dec 4: `https://bluese7en.com/`, `http://bluese7en.com/` and `https://www.bluese7en.com/` all land on `https://brianselzer.com/`, and `https://www.brianselzer.com/` lands on the bare host. Two gaps remain. I could not read the status code from here, so 301 versus 302 is unconfirmed (check with `curl -sI https://bluese7en.com/` and look for `301`). And the redirect only covers the root: `http://bluese7en.com/work.html` returns a 404 on bluese7en.com instead of forwarding to `brianselzer.com/work.html`. If anyone shares a bluese7en.com deep link, it breaks. The fix is a path-preserving 301 rule at wherever that redirect lives (registrar forwarding or Cloudflare). Canonicals, `robots.txt` and `sitemap.xml` already point only at brianselzer.com.
9. This file and the board live in `docs/`. On GitHub Pages anything in the repo root is public, so move or delete `docs/` before merging to main if Brian does not want it served.

## Seeing the rendered pages without downloading files

Two ways that need nothing from Brian. The preview URL above is public. The board is also at `https://raw.githubusercontent.com/brianselzer/brianselzer.github.io/v2/bluese7en-commercial/docs/V2-pass4-review-board.jpg`.

## Prompt for Marshall

Marshall, the Pass 4 build is on the preview link above. Please open the review board first, then the live page at 390, 768 and 1440 wide. I would like your read on three things. First, does the hero panel have the right proportions for the Living System art, and what aspect ratio should I lock for desktop and mobile? Second, the Industries list and the capability cards have room for your icons and small graphics, so tell me the box size you want and I will set it. Third, now that the italic accent is gone, do the headlines hold together as one voice, or do you want one place with a deliberate emphasis? Flag anything that reads as template again. Please do not add new sections or motion before Sunday.
