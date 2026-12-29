# Group KR — 10 Korean video / film / VFX studios (website teardown)

Researched 2026-12-19. Screenshots in `shots/kr-*`, raw data in `data/kr-*.json`.
Method: 6 sites measured in a real browser with `extract.cjs` (computed fonts, sizes, tracking, colors). 4 sites (Westworld, Mofac, Lumpens, VIVE) blocked the browser (403 / captcha / "access restricted"), so their fonts and colors come from Firecrawl `branding` + Firecrawl screenshots. Those values are less exact, and sizes marked "est." were read off the screenshots.
Dropped because they are dead, parked or unreachable: 위지윅스튜디오 (domain parked/for sale), 스튜디오 좋, 레드피터, 디지페디, GDW, 로커스, 리젠드필름 (no response from this network).

## 1. Site table

| # | Studio | URL | Hero type | Background | Heading font / size / weight / tracking | Body font / size | Korean font | Nav items | How work is shown | First-screen copy | Pricing / sales language |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 돌고래유괴단 Dolphiners Films (top KR ad-film studio) | dolphiners.com | **Logo only** (pictogram head + dolphin, centred) | #000 | No headings. Only the text is the address, set in Acier BAT Solid 17px/400, +0.34px (+2%), all caps | Acier BAT Solid 17px | None (Korean name is in the logo image) | None. YouTube, IG and mail icons only | **Not shown at all.** The work lives on YouTube | ~10 words (address and phone) | None |
| 2 | 자이언트스텝 Giantstep (KOSDAQ, VFX/real-time) | giantstep.com | **Autoplay fullscreen reel** (digital-human face with wireframe) | #111 | Proxima Nova 72px/700, −1.12px (−1.6%), UPPERCASE, line-height 1.0 | Proxima Nova 14px/600 (card titles) | Noto Sans KR | ABOUT · WORK · GIANT-LOG · CAREER · VENDOR · CONTACT, KR/EN, search | 4-column 16:9 thumbnail grid, title plus client (Netflix, Laufenn, EIDER), filter by LIVE ACTION / CINEMATIC / VFX… | 6 words: "GLOBAL CREATIVE TECH STUDIO / GIANTSTEP / WATCH REELS" | None |
| 3 | 덱스터스튜디오 Dexter Studios (KOSDAQ, VFX/DI/sound) | dexterstudios.com | **Text** on black. Fullpage section slider with dot pager | ~#0a0a0a (body #fff) | Open Sans ~48px/600 (est.), centred, normal tracking | Open Sans 17px nav. Section h2 22px/400 +0.5px | Noto Sans KR, Malgun fallback | ABOUT · WHAT WE DO · SHOWREELS · NEWS · IR · CONTACT, EN/KR/CN, hamburger | Fullpage sections per service. Separate SHOWREELS page | 8 words: "Dexter Studios, where the imagination becomes reality." | None. IR and 공시정보 (disclosures) in the menu |
| 4 | 매크로그래프 Macrograph (film VFX, Blue Dragon winner) | macrograph.co.kr | **Autoplay video background** (rendered grey in capture) with centred slogan | #000, nav #181818 | Arial 48px/700 | **Gulim** 16px, #969696 | Gulim (system) | Home · About · Reels · Projects · Contact · Languages | One poster image plus "More Projcts" (typo on the live site). Trophy photos | 3 words: "Beyond Your Imagination" | None. Award and government-commendation lists |
| 5 | 쟈니브로스 Zanybros (MV / film / series, est. 2001) | zanybros.com | **Text**: giant wordmark | #0A0A0A, text #F5F4F0 (warm off-white) | **Arial Black 196px/900, −13.7px (−7%)**. Section h2 Arial 68px/500, −2.8px (−4%) | Labels Arial 10px +0.45px uppercase. Korean paragraph ~15px | Apple SD Gothic Neo, Noto Sans KR fallback | STUDIO · WORKS · ARCHIVE · CONTACT, KR/EN | 4-column poster grid with category, year, festival line ("SUNDANCE 2027 · 공식 선정"), PRESS / TRAILER links. Filter includes "AI CONTENT". Shows "871 작품" count | ~45 words (wordmark, genre list, "1,700+ PRODUCTIONS", 2 Korean sentences) | None |
| 6 | 포스크리에이티브파티 4th Creative Party (VFX/animation) | 4thparty.co.kr | **Still** logo and intro copy, then a fullwidth still slider with "PLAY REEL" button | **#F1F1F1 / white (light)** | Noto Sans KR ~30px/700 (est.). Slider title Open Sans ~40px/700 | Noto Sans KR 16px / 26px, #676767 | Noto Sans KR | ABOUT · VISUAL EFFECTS · ANIMATION · NEW MEDIA · INSIDE 4TH · CAREER · CONTACT · NOTICE | 3 big category tiles, then a slider of film stills (Asura), then 3-column news cards | ~50 words (English claim plus 2 Korean paragraphs) | None |
| 7 | 웨스트월드 Westworld (VFX/DI: Squid Game, 파묘) | westworld.co.kr | **Autoplay fullscreen reel** (embedded video, "SCROLL TO EXPLORE") | #151515 | Pretendard / Open Sans. h2 62px (Firecrawl). Nav widely tracked caps | Pretendard 16px | **Pretendard** | Hamburger "MENU" only, plus KO/EN. Vertical "WESTWORLD STORY" side tab | Portrait poster grid (540×800) with year/type filter: Squid Game 2, 눈물의 여왕, 파묘, 우영우 | ~3 words | None. Patents, festival news |
| 8 | 모팩스튜디오 Mofac Studios (VFX, *King of Kings*) | mofacstudios.com | **Autoplay fullscreen CG clip** (eagle) with giant "MOFAC STUDIOS" wordmark | Dark #111 with **blurred colour-blob gradients**, later white sections | Outfit ~150px/700 hero (est.). Section "More Powerful / Visuals for **CREATIVITY**" with a cyan keyword | Outfit ~14px | Pretendard / Noto Sans KR fallback | About · IP · Virtual Platform · VFX · Works · News · Contact, EN/KR | Carousel of 3 stills inside corner brackets. Circle-diagram pipeline. Works page | 2 words + "SCROLL" | Agency copy: "your dedicated partner", "cutting-edge technology", funding news (₩6B) |
| 9 | 룸펜스 Lumpens (BTS, IU, Sunmi MVs) | lumpens.com | **Featured video still with play button** (click to play) | #000 | Logo image (condensed caps). No CSS headings | Apple SD Gothic / Malgun 14px | System Korean fonts | Left sidebar: About · Works (Commercial / Experiment / Music Video / V.A.J.P / Visual Art), 3 social icons | 1 big featured video, then a 3-column 16:9 grid with "Song – Artist" captions | 0 words beyond the nav | None |
| 10 | 비브스튜디오스 VIVE Studios → now "VIV Technologies" | vivestudios.com (redirects to imweb) | **Fullscreen still slider** with arrows, caption cut off at the left edge | #000 header / #191919 | Questrial ~48px (est.), slider caption | Questrial 16px | Pretendard fallback | ABOUT US · INDUSTRY SOLUTION · VIT · SNAPAI · NEWS · IR · JOIN US · •••, language dropdown | Image slider of event/exhibition work (Osaka Expo) | ~5 words | B2B "Industry Solution" language. No prices |

## 2. Cross-site patterns (counted across all 10)

- **First screen is dark in 9/10.** Background is pure black or near-black (#000 ×3, #0A0A0A–#191919 ×6). The only light site is 4th Creative Party (#F1F1F1), and it reads as the most dated. Dark here means off-black around #0A0A0A–#151515 more often than pure #000 (6 vs 3).
- **The palette is monochrome plus at most one accent in 10/10.** Accents are small and used sparingly: Westworld gold #C2AC85, Zanybros red on the "+" and "." only, Mofac cyan, 4th magenta button. 6/10 use no accent colour at all on the first screen.
- **The brand name is the largest type on the first screen in 6/10**: Dolphiners (logo), Giantstep (72px wordmark), Dexter (headline starts with the name), Zanybros (196px), Mofac (~150px), 4th (logo graphic).
- **First-screen copy is tiny.** Median is about 5 words. 7/10 have 10 words or fewer. Only Zanybros and 4th go past 40, and both place it below a big wordmark or logo.
- **Video or full-bleed imagery is the hero in 6/10.** 4 use an autoplay reel (Giantstep, Macrograph, Westworld, Mofac), VIVE uses a fullscreen still slider and Lumpens a featured video still. The other 4 are logo or text only (Dolphiners, Dexter, Zanybros, 4th). **No site uses stock or illustrated imagery. Every image is the studio's own frame.**
- **Nav labels are English in 9/9 sites that have a nav, even on Korean-language pages.** 6/10 set them in UPPERCASE. Median is 6 top-level items. Verbs appear 0 times (no "문의하기", "Get started" or "Book now").
- **A language toggle (KR/EN, sometimes CN) appears in 7/10.** These studios sell to global clients and want that to show.
- **Pricing, packages or a "get a quote" CTA appear on the first screen in 0/10.** Contact is a quiet nav item (8/10) or just an email icon (Dolphiners).
- **Work is shown as a grid of real frames in 6/10**: Giantstep and Zanybros 4-col, Lumpens 3-col, Westworld posters, 4th news cards, Macrograph poster. Captions use a fixed format: Title / Client or Artist / Year / Category. Filters by category appear in 3/10 (Giantstep, Zanybros, Westworld).
- **One font family per site in 8/10** (plus a Korean fallback). Macrograph and 4th mix two, and both look dated.
- **Typography numbers:**
  - Body text median **16px** (range 14–17px). Korean paragraphs run at line-height about 1.6 (4th: 16/26).
  - Display headings use **negative tracking**: Giantstep −1.6%, Zanybros −7% at 196px and −4% at 68px.
  - **Small labels go the other way**: uppercase with positive tracking (+2% to +4.5%), at 10–12px (Zanybros, Dolphiners, Westworld "SCROLL TO EXPLORE").
  - Heading weights cluster at **600–900**. Light display weights appear only on Mofac and VIVE.
- **Korean font:** Noto Sans KR in 4/10, Pretendard in 2/10 (+2 as fallback), and OS system fonts in 3/10 (Gulim, Apple SD Gothic Neo, Malgun). **No site uses a decorative or serif Korean display face.** Korean is always set as quiet body text, and English carries the display role.
- **Platforms are mostly off-the-shelf.** 3/10 run the same WordPress theme, Salient (Dexter, 4th, Westworld; identical "Hit enter to search or ESC to close" string and the linecons/steadysets icon fonts). The others: Squarespace (Dolphiners), imweb (VIVE), WP 4.3 (Lumpens). **The template does not make them look cheap. Weak footage, cliché slogans and leftover UI do.**
- **Credentials are shown as facts, never adjectives**: titles (Squid Game, 파묘, BTS "IDOL"), numbers ("1,700+ productions", "EST. 2001", "871 작품"), festival lines ("SUNDANCE 2027 · 공식 선정"), awards (Blue Dragon), client names under thumbnails. 3/10 are listed companies and link IR (Giantstep, Dexter, VIVE).

## 3. Human-made and expensive vs AI/template

### What makes these feel human-made and expensive
1. **Restraint as a status signal.** Dolphiners is arguably the most famous ad studio in Korea. Its homepage is one pictogram, three icons and an address, with zero work, zero copy and zero CTA. The brand assumes you already know them.
2. **The footage is the design.** Giantstep opens on an extreme close-up of a digital human with its topology wireframe visible. That one frame proves the craft. Mofac's first frame is a photoreal CG eagle feather-by-feather. Nothing is decorative.
3. **Big type set tight, small type set wide.** Zanybros sets the wordmark in Arial Black at 196px with −7% tracking next to 10px tracked-out uppercase labels ("THE STUDIO", "SEOUL, KOREA · EST. 2001"). It uses only free system fonts, which shows the expensive feel comes from scale contrast and spacing, not from a paid font.
4. **Asymmetry and hairlines.** Giantstep puts the headline bottom-left and the wordmark bottom-right, joined by a 1px rule with "WATCH REELS >" under it. Zanybros uses full-width 1px dividers and right-aligned stat and CTA. Layout reads like a film title card, not a web template.
5. **Warm off-white on off-black** (Zanybros #F5F4F0 on #0A0A0A, Westworld #151515) instead of #FFF on #000.
6. **Specific, checkable credits**: title, client, year, festival, press links (Zanybros), filters by craft (Giantstep). The tone is a filmography, not marketing.
7. **Custom logotypes** (Dexter, Westworld, Lumpens, the Dolphiners pictogram). Their marks are drawn; the type around them stays neutral.
8. **Terse English nav** (WORK / STUDIO / CONTACT), with Korean kept for one or two plain explanatory sentences.

### What reads as AI-made or template
1. **Mofac** is the clearest example of the "AI/agency template" look:
   - Blurred colour-blob gradient backgrounds and a neon-cyan highlighted keyword ("Visuals for **CREATIVITY**").
   - Glowing circle process diagram, rotating three-word slogans ("More Powerful Visuals for CREATIVITY / TECHNOLOGY / STORY").
   - "your dedicated creative partner" copy, and initial-letter acronyms highlighted in cyan ("**E**ngine **N**arrative **E**nhancement").
   - The CG work underneath is excellent, but the page wrapper makes it feel generated.
2. **Cliché slogans about imagination**: "where the imagination becomes reality" (Dexter) and "Beyond Your Imagination" (Macrograph). Abstract promises like these are what generators produce by default. The strong sites state facts instead.
3. **Builder and slider tells**:
   - VIVE (imweb) runs a fullscreen image slider with circular arrow buttons and a caption clipped at the edge.
   - 4th uses a saturated magenta "PLAY REEL" button with big chevron arrows, and still shows a leftover "No menu assigned!" string.
   - Macrograph uses Bootstrap, Arial/Gulim, a typo ("More Projcts") and trophy photos on black.
4. **Mixed families and system Korean fonts** (Gulim on Macrograph, Malgun/Apple fallbacks) read as unmaintained, not premium.
5. **Light grey corporate layout** (4th: white background, grey #676767 body text, 3 equal category tiles) reads like a corporate brochure, not a studio.
6. **Absent from every strong site, and therefore what to avoid:** emoji, rounded pill cards with drop shadows, purple-to-blue gradients, 3-up icon feature cards, "Get started / 지금 시작하기" buttons, testimonial carousels, pricing tables, stock photos.

## 4. Fonts found

| Font family | Where | License | Closest free (OFL / open) alternative |
|---|---|---|---|
| **Proxima Nova** | Giantstep (all text) | Commercial (Mark Simonson) | **Figtree** or **Montserrat** (Google, OFL); Metropolis (OFL) is closer in proportions |
| **Acier BAT Solid** | Dolphiners (via Adobe Fonts) | Commercial (Typofonderie, Adobe Fonts) | Wide geometric display caps: **Archivo** Expanded ExtraBold or **Unbounded** (Google, OFL) |
| **Arial Black / Arial** | Zanybros (display and body), Macrograph h1 | Commercial (Monotype, bundled with OS) | **Archivo Black** / **Inter** Display Black for the display; **Inter** or **Pretendard** for body |
| Open Sans | Dexter, 4th, Westworld | Free (OFL / Apache, Google) | Already free |
| Noto Sans KR (본고딕) | Giantstep, Dexter, 4th, Zanybros fallback | Free (OFL) | Already free |
| Pretendard | Westworld; fallback on VIVE and Mofac | Free (OFL) | Already free |
| Outfit | Mofac | Free (OFL, Google) | Already free |
| Questrial | VIVE | Free (OFL, Google) | Already free |
| Roboto | 4th (minor) | Free (Apache) | Already free |
| Source Code Pro, Libre Franklin, Fjalla One | Dolphiners (Squarespace-loaded, not visible) | Free (OFL) | Already free |
| **Gulim** | Macrograph body | Commercial system font (Microsoft/Hanyang) | **Pretendard** or **Noto Sans KR** |
| **Malgun Gothic** | Dexter / Lumpens fallback | Commercial system font (Microsoft) | **Pretendard** (closest modern KR sans), **SUIT** |
| **Apple SD Gothic Neo** | Zanybros, Lumpens | Commercial system font (Apple / Sandoll) | **Pretendard** (designed to match Apple SD Gothic Neo + Inter) |
| Custom logotypes | Dexter, Westworld, Lumpens, Dolphiners pictogram | Proprietary artwork | n/a. Acto needs its own drawn wordmark |

Takeaway for Acto:
- **Pretendard** for Korean (and as the Latin fallback). It is the de-facto premium choice and visually matches Apple SD Gothic Neo.
- One **tight-tracked Latin display face**: Archivo / Inter Display at weight 700–900 with −3% to −7% tracking, or Figtree as a free stand-in for Proxima Nova.
- Small UPPERCASE labels at +4–8% tracking.
- No commercial fonts are needed. Zanybros shows the look comes from scale and spacing.

## 5. Industry notes visible on the sites

- **What they sell:**
  - VFX / CG / DI for film and OTT series (Westworld, Dexter, Mofac, Macrograph, 4th).
  - Real-time, virtual production and digital humans (Giantstep, Westworld, Mofac, VIVE).
  - Music videos and ad films (Lumpens, Zanybros, Dolphiners).
  - Animation and IP (Mofac *King of Kings*, 4th *Robot Trains*-style kids animation).
  - Several now sell AI pipelines: Westworld advertises an "AI integrated virtual-production" patent, VIVE now sells "SNAPAI", and Zanybros has an "AI CONTENT" work category. Premium studios are folding AI into the pipeline **without making the site look AI**.
- **Clients shown:** Netflix (Squid Game; "넷플릭스 코리아 10주년"), K-pop labels (BTS, IU, Sunmi, T Yoon Mi-rae), brands (Laufenn, EIDER, LG), game publishers (NCSoft *Blade & Soul 2*), Chinese blockbusters (*Operation Red Sea*), Expo 2025 Osaka.
- **How they present credentials:**
  - Title lists and poster grids (Westworld, Zanybros).
  - Cumulative counts ("1,700+ productions", "871 작품", "EST. 2001").
  - Festival and award lines (Sundance, Blue Dragon, Venice news on Westworld).
  - Press links per project.
  - IR and disclosure pages for listed companies (Giantstep, Dexter, VIVE).
  - Funding news (Mofac ₩6B).
- **Sales motion:** pure B2B and relationship-based. **0/10 show prices, packages, booking or a quote form on the home page.** Contact is a nav link or an email icon. This is the main gap between these studios and a consumer product like Acto's kids video. Acto will need a clearer path to buy, but these sites suggest putting it **behind** the work (a quiet "제작 문의" after the reel and grid), not in a hero CTA.
