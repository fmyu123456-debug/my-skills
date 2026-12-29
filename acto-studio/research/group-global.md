# Group: Global top commercial / film production companies (10 core + 4 supplementary)

Captured 2026-12-19 with `extract.cjs` (Playwright Chromium, 1440x900 desktop + 390x844 phone) plus a second probe that measured
every visible text node in the first 900px (nav size/weight/tracking, largest type, first-screen word count, video elements).
Data: `data/gl-*.json` + `data/smuggler.json`. Screenshots: `shots/gl-*-desktop.jpg`, `-desktop-2.jpg`, `-phone.jpg`.

Capture caveats (read before trusting a screenshot):
- Headless Chromium has no H.264, so some Vimeo-hosted hero reels render as black frames (Iconoclast, Tool, Stink first frame). The
  DOM still confirms a 1440x900 `<video autoplay muted>` at top 0, so they are counted as autoplay reels.
- Dead / blocked, replaced: **Object & Animal** (proxy tunnel fail, then blank page), **RSA** (`rsafilms.com` serves a bot
  "Please wait while your request is being verified" wall to the phone capture; desktop got the region picker), **MJZ** (homepage is
  only a logo + DIRECTORS / CONTACT / SALES splash, nothing to analyse). Kept as supplementary rows only.

## 1. Table

Core 10 = Smuggler, Park Pictures, Biscuit, Anonymous Content, Prettybird, Somesuch, Pulse Films, Iconoclast, Stink Films, Academy Films.

| Studio | URL | Hero type | Background | Heading / display font (size, weight, tracking) | Body / small font | Nav items (desktop) | How work is shown | First-screen copy | Sales language |
|---|---|---|---|---|---|---|---|---|---|
| Smuggler | smugglersite.com | Full-bleed autoplay reel (1440x900 Vimeo, muted) | Warm cream from footage (~#EFE6DC); logo gold-beige rgb(190,178,142), nav dark green-grey rgb(52,62,59) | ABC Diatype 57.6px w800 -1.8px (-0.03em) UPPER (wordmark); headlines 48px w500 -0.96px UPPER | ABC Diatype 16px w500 +0.08px | 6: Commercial, Music Video, Theatre&Live, Film&TV, Work, About - 18px w700 UPPER | Reel first, then work grid / news on scroll | ~0 sentences. Only nav + 5-column footer row (Instagram / Culture / LA / NY / London) at 12px | None |
| Park Pictures | parkpictures.com | Stack of full-screen autoplay clips (each 1440x900, muted loop), one per scroll | Footage; chrome white #FFF | Untitled Sans 36px w400 -0.05px (title), 24px w400 (director) - **one weight across the whole site** | Untitled Sans 14px w400 | 6: Directors, Work, Film & Television, About, News, Contact - 15px w400 sentence case, inactive items 50% grey | Full-screen vertical scroll, caption bottom-left "Artist - Title / Director" | 2 lines (project + director) | None |
| Biscuit Filmworks | biscuitfilmworks.com | Full-bleed autoplay bg reel with roster on top | Black #000 / footage | Helvetica Now Display 76px w900 (wordmark "Biscuit."); roster names ~28px w800 | Helvetica Now 400 | 2: Directors, Menu (~15px bold, est.) | **Director list over video; hovering a name swaps the background reel** (hover-preview) | 30 director names in 3 columns, zero sentences | None |
| Anonymous Content | anonymouscontent.com | Full-bleed hero carousel (stills/animated, no `<video>`), arrows | Footage; text #222 | Akkurat 44px w400 **+4px (+0.09em)**, project title UPPER | Akkurat 18px | 0 visible (hamburger left, logo right) | Full-bleed slider, centred "ARTIST / Title / Directed By: Name" | 3 lines of credit | None (one "Founded in 1999... talent comes first" line in DOM, not in hero) |
| Prettybird | prettybird.co | Inset autoplay video (1344x742, 48px side margins), muted loop | Black #000, white text | Söhne (Klim; served as Buch/Kräftig/Halbfett) 100px w400 -0.6px UPPER for director name; client 36px Halbfett UPPER | Söhne Buch 14-20px | 1: MENU (20px Kräftig UPPER) + centred bird glyph logo | Large framed videos stacked, huge director name overlapping frame edge; editorial interview features | Director name + "Explore" | None |
| Somesuch | somesuch.co | Editorial: 64px headline then inset autoplay video (1050x591) | White #FFF, black text | Lateral Expanded Heavy 64px lh 0.96 (headlines); menu 56px | Lateral Extended Medium 20px; Lateral Standard 16px | 0 visible (logo + 2-bar menu icon) | Magazine feed: headline "Director for Client, Title" + video, alternating sizes | 8 words | None (has Shop / "Order now" for its print magazine, not services) |
| Pulse Films | pulsefilms.com | Custom lettered wordmark on solid colour, then framed autoplay video under it | Deep green rgb(20,36,31), bone text rgb(235,234,219) | Logo is drawn lettering (image); no HTML heading | Aether AMono 16px w400 +1.12px (+0.07em) UPPER | 4, **one in each corner**: Directors, Work, About, Contact | Framed video behind wordmark; work on separate page | 4 words (the nav) | None |
| Iconoclast | iconoclast.tv | Full-bleed autoplay reel, **chapter numbers 1-10 + progress bar** | Near-black #090909 | Replica (Lineto) 38-73px w700/850 UPPER; project credit bottom-right | Replica 12px w700 +0.8px UPPER | 8: Directors, Film+TV, Management, Photographers, Music / U.S., Contact, Legals - 12px | Numbered reel playlist; title "CLIENT / Title" bottom-right | 2 lines | None |
| Stink Films | stinkfilms.com | **Mosaic grid of autoplay tiles** (960x540 + 480x540 ...) | Black #000 | ABC Whyte Inktrap bold ~30px UPPER director names on tiles | ABC Whyte Light 11.5px | 3 in a floating pill: Latest / Directors / About + region (UK) selector, 12px Inktrap UPPER | Asymmetric grid, every tile a live clip, name overlaid | Director names only | None |
| Academy Films | academyfilms.com | Full-bleed autoplay slider (1440x848), < > arrows | Black bar + footage | Futura PT 48px w500 **+4px (+0.08em)** UPPER title; director in Futura Light | Baskerville Display PT 18px (roster) | 6: Directors \| Photographers (top bar), Work, Socials, ACADEMY, About, Contact - 15px w500 +2px UPPER | Fullscreen slider, centred "TRAILER 'DEER WOLF' / JACK DRISCOLL" | 2 lines | None |
| *Supplementary* | | | | | | | | | |
| Hungry Man | hungryman.com | Full-bleed autoplay slider with thin-line outline monogram over it | Footage; footer warm off-white rgb(247,244,237) | Neue Montreal; "See All Directors ->" 38px w400 | Neue Montreal 12px +0.12px UPPER | 5: Directors, About, Entertainment, Contact, News & Awards (12px UPPER) | Slider + dot pager, caption "PROJECT / Client" left, "DIRECTOR / name" right | 2 credit lines | None |
| Tool of NA | toolofna.com | Black, video (black in capture) then big text list | Black | Neue Machina 38px UPPER statement; CONTENT / AI / EXPERIENCE ~140px | Nouvelle Grotesk | 3: News, About, Contact (20px, centred) | Capability rows with hover video | "We are a creative studio that specializes in" - the only positioning sentence in the set | Soft (capabilities incl. "AI") |
| MJZ | mjz.com | Text splash only | White, black letterbox bars | UniveCon (Univers Condensed) 14-20px w300 UPPER | - | 3: Directors, Contact, Sales | Behind "Directors" | 4 words | "Sales" = rep list, not a pitch |
| RSA Films | rsafilms.com | Region picker then autoplay grid (17 videos) | White | Helvetica Neue 36px w500 | Helvetica Neue 14px | Directors, Photographers, News, Contact, Black Dog, UK/EU/US/ASIA | Grid with "Client / Dir. Name" captions | Region prompt | None |

## 2. Cross-site patterns (core 10)

| Pattern | Count | Evidence |
|---|---|---|
| Moving footage is the first thing you see (autoplay, muted, looping or chaptered) | **9/10** | All except Anonymous (animated stills carousel). Pulse shows it ~1s after the wordmark. |
| ...and it is full-bleed edge to edge | 6/10 | Smuggler, Park, Biscuit, Anonymous, Iconoclast, Academy. Inset/framed: Prettybird, Somesuch, Pulse. Grid: Stink. |
| No value-proposition sentence / tagline in first screen | **10/10** | Max first-screen sentences = 0. Only supplementary Tool has one. |
| No CTA button ("Get a quote", "Book", "Start project") anywhere on first screen | **10/10** | "Contact" is just a plain nav word in 8/10; the 2 others hide it behind Menu. |
| Zero sales/pricing/testimonial/stats sections on home | **10/10** | Not one "trusted by" logo bar, star rating, counter or pricing table. |
| Every piece is credited like a film credit (Client / Title / Director) | **9/10** | Pulse is the exception (homepage is brand-only). |
| One type family for the whole site (weights/widths of the same family count as one) | **8/10** | Exceptions: Academy (Futura PT + Baskerville Display PT), Pulse (two monos). Park uses literally one weight (400). |
| Primary family is a grotesk / neo-grotesk sans | **8/10** | Diatype, Untitled Sans, Helvetica Now, Akkurat, Söhne, Lateral, Replica, Whyte. Not: Pulse (mono), Academy (Futura geometric). |
| Font weights actually loaded <= 3 | 8/10 | Park 1, Anonymous 1, Biscuit 2, Stink 2, Pulse 2, Iconoclast 3, Prettybird 3, Somesuch 3; Smuggler 4, Academy 6+. |
| All fonts are commercial/foundry fonts (none from Google Fonts) | **10/10** | Klim, Dinamo (ABC), Lineto, Monotype, Grilli, Lateral, Adobe Fonts (Futura PT). 0 sites load Inter/Poppins/Montserrat. |
| Dark base (black / near-black / deep colour) or footage-only chrome | 7/10 | Biscuit, Prettybird, Pulse, Iconoclast, Stink, Academy, Anonymous. Light: Smuggler (cream), Somesuch (white), Park (white chrome). |
| No gradients, glows, glass blur, drop shadows, rounded cards | **10/10** | Only rounded element in the whole set: Stink's floating nav pill. Video frames are hard-edged, radius 0 in 10/10. |
| <= 6 visible nav items on desktop | 9/10 | Median 3.5 items. Iconoclast has 8. 3/10 show none (hamburger / MENU only). |
| Nav font size | median **15px** | Measured: 12, 12, 15, 15, 16, 18, 20 (others hidden behind icon). Supplementary 12, 14, 20. |
| Small nav/labels set in UPPERCASE | 6/10 | Smuggler, Prettybird (MENU), Pulse, Iconoclast, Stink, Academy. |
| Small uppercase is tracked open (+0.06 to +0.13em); big display is tracked tight (-0.006 to -0.03em) or left normal | 8/10 follow this rule | Tight big: Smuggler -0.03em, Prettybird -0.006em, Park -0.003em. Open small: Academy +0.13em, Pulse +0.07em, Iconoclast +0.067em. Exception that is deliberate: Anonymous / Academy track their 44-48px titles wide (+0.08-0.09em) - a "film title card" look. |
| Biggest type on first screen | median **~50px** (range 36-100px) | 57.6, 36, 76, 44, 100, 64, (logo image), 73, ~30, 48. Ratio of largest to nav = 3-7x. |
| Mobile collapses nav to hamburger or the word "MENU" | 9/10 | Iconoclast keeps a tiny 5-item row. 4/10 write the word "Menu/MENU" instead of an icon. |
| Custom logotype, not a typed word | 7/10 | Pulse lettering, Iconoclast "IC)NOCL/ST", Prettybird bird claw, Stink fishbone, Anonymous, Academy spaced caps, Biscuit full stop. |

## 3. Human-made and expensive vs AI / template

### What makes these feel human-made and expensive
1. **The footage carries the page, and it is real footage.** 9/10 open on moving image with skin texture, grain, practical light, awkward real framing (Park's bed scene, Prettybird's child on the floor, Academy's gymnast). No illustration, no 3D blobs, no stock. The UI is just a caption on top.
2. **Credits instead of claims.** "Kelsey Lu - So Help Me God / Savanah Leaf" (Park), "SABRINA CARPENTER / Tears / Directed By: Bardia Zeinali" (Anonymous), "TRAILER 'DEER WOLF' / JACK DRISCOLL" (Academy). 9/10 never say "we are", "we create", "premium", "cinematic". Authority comes from names and clients, written like an end credit.
3. **Extreme restraint in type**: one foundry family (8/10), 1-3 weights, no decorative fonts. Park runs the entire site in Untitled Sans Regular only.
4. **Big scale jumps, not many sizes.** Typically just two sizes on screen: a 12-18px label and one 44-100px display line (Prettybird 100px name vs 14px nav = 7x). Template sites use 5-6 evenly stepped sizes.
5. **Tracking used like a typographer would**: tight negative on large grotesk (Smuggler -0.03em), open positive on tiny caps (Academy +2px at 15px). Default `letter-spacing: normal` everywhere is a template tell.
6. **Layout pinned to edges and corners, not centred stacks.** Pulse puts the 4 nav words in the 4 corners; Smuggler spreads its footer into 5 equal columns along the bottom; Iconoclast puts credit bottom-right and chapters bottom-left; Biscuit's roster is a 3-column type list.
7. **Hard edges.** Video frames have 0 radius in 10/10; no shadows, no gradients, no glass.
8. **Colour comes from the footage**, UI colour is 1 neutral + 1 tint at most (Smuggler cream + gold-beige; Pulse forest green + bone). No accent buttons.
9. **Interaction is about watching**: hover-a-name-to-swap-reel (Biscuit), numbered chapters (Iconoclast), live-tile mosaic (Stink). Nothing bounces or fades in per section.
10. **Navigation by people (Directors roster) not by services.** "Directors" is the first nav item in 8/10.

### What reads as an AI / template site (0/10 of these studios do any of it)
- Centred hero: big headline + grey sub-headline + two pill buttons ("Get started" / "View work"). 0/10.
- Purple/blue/teal gradients, glowing orbs, mesh blurs, glassmorphism panels. 0/10.
- Rounded-2xl cards with soft shadows in 3-column "features / why choose us" grids with line icons or emoji. 0/10.
- Inter / Poppins / Montserrat / DM Sans at default tracking. 0/10 load any Google font (the only Montserrat seen was RSA's bot-check page).
- Generic adjectives: "cinematic", "premium", "stunning", "bring your vision to life". 0/10 on the first screen.
- Stats counters, logo walls, star testimonials, pricing tiers, FAQ accordions on the home page. 0/10.
- Every section fading/sliding up on scroll with identical timing. Not observed.
- Illustrated or AI-generated imagery as hero. 0/10 - all hero imagery is shot footage.
- Evenly stepped type scale (16/20/24/32/40/48) and everything left at weight 600-700.

Implication for Acto: the page should be a reel + credits + a roster-like index of pieces, with the sales/pricing/booking moved off the
home screen (or to one quiet "Contact"/"Commission" word), one grotesk family, two sizes, hard-edged video, no gradient or card UI.
The quality bar is set by the footage itself - if Acto's clips look AI, no typography will hide it, so the first-screen clip must be the
single best, most photographic piece.

## 4. Fonts found and closest free (OFL, on Google Fonts) substitutes

Nothing was downloaded. Judgement based on letterforms visible in the screenshots and the known designs.

| Family (site) | Foundry / licence | Closest free substitute | Reasoning |
|---|---|---|---|
| ABC Diatype (Smuggler) | Dinamo, commercial | **Geist** (body) / **Inter Tight** (heavy uppercase display) | Diatype is a rational neo-grotesk with squarish rounds and short descenders. Geist shares the flat, engineered rhythm; Inter Tight at 800 with -0.03em reproduces the dense "SMUGGLER" wordmark. |
| Untitled Sans (Park) | Klim, commercial | **Inter** (400 only) | Untitled Sans is intentionally "generic sans". Inter's neutral, low-contrast forms at 400 and -0.003em tracking give nearly the same voice; keep to one weight like Park. |
| Helvetica Now Display (Biscuit) | Monotype, commercial | **Inter Tight** 800-900 (fallback: Arimo for Helvetica/Arial metrics) | No true Helvetica is on Google Fonts. Inter Tight's tight spacing and big x-height get closest at black weights; its terminals are more open than Helvetica's horizontal cuts, so set tracking -0.01 to -0.02em. |
| Akkurat (Anonymous) | Lineto, commercial | **Instrument Sans** | Both are crisp, slightly condensed rational grotesks with straight-cut terminals and a compact "a"; Instrument Sans holds up with wide +0.09em uppercase tracking like Anonymous uses. |
| Söhne (Prettybird) | Klim, commercial | **Hanken Grotesk** (or Inter Tight) | Söhne is Klim's Akzidenz-Grotesk memory. Hanken Grotesk has the same Akzidenz-style "R", "G" and modest contrast; Inter Tight is the safer fallback for 100px uppercase names. |
| Lateral Standard / Extended / Expanded Heavy (Somesuch) | Commercial | **Archivo** (variable `wdth` 125, `wght` 900) | The look is an extra-wide, very heavy grotesk. Archivo's width axis to 125% plus Black weight is the only Google family that reaches that wide-and-heavy headline; Archivo at normal width covers the body. |
| Aether AMono (Pulse) | Commercial (trial file served) | **Courier Prime** | Pulse's nav is a slab-serifed typewriter mono in tracked caps; Courier Prime is the OFL slab mono with that typewriter texture. |
| GT Pressura Mono (Pulse) | Grilli Type, commercial | **IBM Plex Mono** / Space Mono | Pressura Mono is a grotesk-derived mono; Plex Mono has the same squared, industrial feel. |
| Replica (Iconoclast, served as "Lineto") | Lineto, commercial | **Archivo** (wdth 100) / Space Grotesk | Replica is a grid-cut grotesk with clipped diagonals. Archivo's flat, slightly squared grotesk forms are closest in bold caps; Space Grotesk adds a similar quirky geometry if more character is wanted. |
| ABC Whyte / Whyte Inktrap (Stink) | Dinamo, commercial | **Bricolage Grotesque** | Whyte Inktrap's signature is visible ink traps in heavy weights; Bricolage Grotesque is the OFL grotesk with ink-trap details at small optical sizes and bold weights. |
| Bohemy (Stink, logo use) | Commercial display | - | Logo-only script; do not substitute, a logo should be drawn. |
| Futura PT (Academy) | ParaType via Adobe Fonts, commercial | **Jost** | Jost is an OFL Futura revival: same pointed A/M/N, circular O, single-storey a. Near drop-in. |
| Baskerville Display PT (Academy) | ParaType via Adobe Fonts, commercial | **Baskervville** (ANRT) / Libre Baskerville | Baskervville is a faithful Baskerville with display-friendly contrast; Libre Baskerville is wider and tuned for body text. |
| Neue Montreal (Hungry Man) | Pangram Pangram, commercial licence | **Inter** / Hanken Grotesk | Neue Montreal is a neutral modern grotesk with slightly narrow proportions; Inter at 400 with tiny positive tracking in small caps matches its 12px nav. |
| Neue Machina (Tool) | Pangram Pangram, commercial | **Space Grotesk** | Machina is a geometric "machined" grotesk with wide flat rounds; Space Grotesk has the same tech/mechanical squareness. |
| Nouvelle Grotesk (Tool) | Commercial | **Inter** | Neutral grotesk body face. |
| UniveCon - Univers Condensed (MJZ) | Linotype, commercial | **Roboto Condensed** Light / Archivo Narrow | Univers Condensed's even, upright light caps; Roboto Condensed Light shares the vertical stress and squared rounds. |
| Helvetica Neue (RSA, system stack) | Commercial / system | **Inter** or Arimo | As above. |

Korean pairing note (for Acto): none of these sites carry Hangul. The free Korean grotesk that matches the Inter/Geist/Hanken
family's neutral rhythm is **Pretendard** (OFL, built on Inter + Source Han Sans); set it at the same weights and keep tracking
around -0.01 to -0.02em for large Hangul, 0 for small.
