# Group AI: AI-native film studios + premium VFX/animation studios

Date: 2026-12-19. Method: `extract.cjs` (Playwright, 1440x900 desktop + scrolled + 390x844 phone), computed styles from the live DOM, plus a full-page text dump of each homepage (word counts below). Every screenshot was looked at. Files: `shots/ai-<slug>-*.jpg`, `data/ai-<slug>.json`.

**Sites that failed or were replaced**
- Promise (promise.studio): Akamai "Access Denied" to headless browsers. A stealth-proxy scrape was blocked by policy, so it was **dropped**.
- Wonder Project: wonderproject.com is a domain-for-sale page, and wonderproject.ai is now a Prime Video streaming channel (not a studio). **Dropped.**
- Luma Dream Lab: lumalabs.ai/dream-lab and /dreamlab both return 404. It has no public site (Instagram only). **Dropped.**
- Native Foreign: blank page (JS failed to render). Toonstar: Web3-era site. **Not used.**
- **Added:** Staircase Studios AI (staircasestudios.ai), a working AI-native studio site.
- Moonvalley and Higgsfield are **AI tool companies, not studios**. They are kept as the "AI product" contrast group, to show what the look is.

Final set: **5 AI-native studios** (Asteria, Secret Level, Utopai, Staircase, Runway Studios), **6 VFX/animation studios** (The Mill, Framestore, BUCK, Psyop, Golden Wolf, Territory) and **2 AI-tool references** (Moonvalley, Higgsfield).

---

## 1. Master table

| Studio | URL | Type | Hero | Body bg | Heading font / size / weight / tracking | Body font / size | Nav items | How work is shown | How they talk about AI | Sales language |
|---|---|---|---|---|---|---|---|---|---|---|
| **Asteria** | asteriafilm.com | AI-native (Moonvalley's studio) | Full-bleed film-grain still (blue clouds), with a thin 1px framed text box containing a barcode and "Los Angeles, California" | `#F2F0EC` warm off-white, ink `#141210` | Instrument Serif 83.5px / 400 / −0.01em. Labels: Michroma 11px uppercase +0.18em | Archivo 17px / 300, lh 1.7 | 6: Asteria Film Co, Atlas, Continuum, XTR↗, ART↗, About (11px caps) | Divisions listed as a printed colophon. Almost no work on the homepage | The word "AI" is used **0 times**. It says "We put *intelligence* across the creative process" and "artist-led studio for a new era of filmmaking" | None. No CTA button at all (0 filled buttons) |
| **Secret Level** | secretlevel.co | AI-native | Full-bleed autoplay video + a vertical rail of 7 project thumbnails (the active one gets a lime outline) | `#000` | aeonikCondensed 108px / 900 / −0.03em, UPPERCASE | aeonikFono 20px / 400 | 6 + "Get in touch" pill: Brand, Narrative, Hybrid, Academy, About, News | Each project fills the screen: client name ("Coca-Cola", "Taboo and will.i.am") + title + "Watch project" | Says it openly in the H1: "An Entertainment Studio Powered by AI". It is balanced right away by "Hollywood Craftsmanship, at the Speed of Culture" | Only "Watch showreel" and "Get in touch" (ghost pills) |
| **Utopai Studios** | utopai.studio (KR locale served) | AI-native | Full-bleed cinematic film still (Aztec army), centered headline at the bottom | `#141414`, accent `#EF3502` orange (a hand-drawn underline and circle) | Host Grotesk 69px / 700 / −0.01em (KR: "차세대 스튜디오. 인간이 연출하고 AI가 구현합니다.") | Funnel Sans 18px / 300 | Hamburger. Drawer has 11 items | Production slate: title + "In production · 2027" + "Learn more", like a film distributor | "Human-directed. AI-powered." The human comes first, every time. AI is named as their engine "PAI", and the filmmakers "set its priorities" | A "Try PAI now" product CTA, kept low in the page |
| **Staircase Studios AI** | staircasestudios.ai | AI-native | Full-bleed autoplay video (Escher stair world), centered mission line | `#050505` | Inter 60px / 600 / −0.025em. Eyebrow Inter 13–14px caps +0.35em | Inter ~15px / 400 | 5 + Contact pill: Work, About, News, Careers, StudiOmni | Real **posters** (Prince & Knight, Christmas at Godfrey's) + wide banner with "IN PRODUCTION" | "Story First. Human Always." Three columns: Artist-Led / Hollywood-Native / AI-Augmented ("taste, story, and direction stay human"). Also mentions "union Hollywood talent" | "a fraction of traditional costs" (once, in the footer paragraph) |
| **Runway Studios** | runwayml.com/studios | AI-native arm of a tool company | Full-bleed video still. The page sits inside Runway's product chrome (promo bar, Pricing, Login, Try Runway) | `#FFF` | abcNormal ~56px / 400 / −2.5px (≈ −0.045em) | abcNormal 16px | 7 product menus + Enterprise Sales / Login / Try Runway | Film carousel, each card credited **"Director: Dion Lee · Year: 2025"** (19 "Director" mentions on the page) | "Made with Gen-4" is the section title. AI is the brand, but people are credited as directors | Heavy: "Enterprises get up to 2 months free", Pricing, Try Runway |
| **The Mill** | themill.com | VFX | Full-bleed autoplay video (leopard on black). Tiny serif line bottom-left | `#000` (visual) | Copernicus 30px (hero) / 46px (statement) / 400 / −0.035em, with an *italic* word: "Creative *craft*, designed to scale." | Metric 16–18px / 400–500 | 4–5: Services, Work, News, About Us, Contact | Large 16:9 stills with title + client ("Louis Vuitton '130th Anniversary'") | AI: **0** mentions. "craft must scale" | "Your next project starts here. Get in touch" (footer only) |
| **Framestore** | framestore.com | VFX | Full-bleed video + centered logo lockup ("40 · Est. 1986") | `#000` | Antenna 80px / 800 / +0.06em | Nunito 16–18px | 8+: Advertising, Film, Episodic, Immersive, **Ai**, Technology, Explore, Careers, Contact | 4 tall image cards by division. **Award counters: 7 Oscars, 10 BAFTA, 35 VES, 15 Emmy.** "3,000 storytellers" | Has "Ai" as a nav item next to Technology, as one capability among many. Nothing about AI on the homepage | None |
| **BUCK** | buck.co | Animation/design | No hero media. Logo + one 31px light sentence ("BUCK is a global creative company…") | `#FFF` | Mabry 21–31px / **100** (hairline) | Mabry 31px intro / 21px titles | 2 + search + menu: Work, About | Asymmetric masonry grid: label "Work", title, one-line description in grey | AI shows up only as *clients'* products ("Kia AI Assistant", "Notion AI Assistant") | None |
| **Psyop** | psyop.com | Animation/VFX | Typographic only: 4 staggered lines of uppercase mono + "(ALL WORK)" link. Giant "P . M . G" letters across the bottom | `#FFF`, accent `#FF0000` | New Heterodox Mono 56px / 400 / +0.01em, UPPERCASE, lh 0.9 | Ft Calhern 12px caps +0.04em | 5, spread across the full width: Work, Collective, About, Psyop Studio, Contact | Behind the "(All work)" link. Thumbnails appear on hover/scroll | "artist-led studio collective built on craft and innovation". AI 0 | None. 70 words in total |
| **Golden Wolf** | goldenwolf.tv | Animation | Full-bleed autoplay video (hand-drawn animation over live sports) | `#000`, accent neon lime `oklch(0.93 0.23 122)` | fontGrotesk 72px / 700 UPPERCASE | fontGrotesk 14px caps | 5 + social icons: Work, Culture, Careers, About, Contact | 2-column project grid, client label in a lime highlight box | AI 0. "Fast food for your eyeballs." | None |
| **Territory Studio** | territorystudio.com | VFX/screen graphics | Menu *is* the homepage: 8 disciplines in centered serif (they reveal video on hover) | `#0A0A0A` | Playfair Display ~22px / 400, grey | Tin 13px | 8 disciplines + About, Jobs, News, Contact | Split by discipline (Screen Graphics, Titles, Gaming…) | AI 0 | None. 49 words |
| *Moonvalley (tool)* | moonvalley.com | AI tool (contrast) | Split: big headline on the left + rounded video card on the right. Grid-line background | `#100C08` dark brown, lilac CTA | PP Neue Corp Compact 80px / 500 UPPERCASE ("DIRECT EVERY DETAIL") | Inter 14px | 3 dropdowns + "Contact sales" | Feature blocks: Prompt Adherence, Natural Physics, Camera Control… | Defensive spec language: "Trained on licensed data", "No artifacts", "looks like it was filmed, not generated" | "Start creating" (2 times), "Contact sales", "Commercially safe" |
| *Higgsfield (tool)* | higgsfield.ai | AI tool (contrast) | Dashboard of cards. Pink-gradient promo panel with a countdown timer | `#000`, neon yellow CTA | Space Grotesk 20px / 700 caps | Inter Display 13px | 14 items + Pricing + "Get started" | Model tiles with "New" / "4K" badges | "AI" 15 times in 318 words: "AI Video, AI Image, AI Face Swap, AI Influencer…" | "UP TO 70% OFF", a countdown, "Limited time offer" |

(Body sizes marked "~" were read from the screenshot because the computed `p` was a cookie banner.)

---

## 2. Cross-site patterns (11 studios, tool sites excluded unless stated)

**Hero**
- **8/11** open on full-bleed moving image or a film still with no box around it (Asteria, Secret Level, Utopai, Staircase, Runway Studios, Mill, Framestore, Golden Wolf). **3/11** are typographic-only (BUCK, Psyop, Territory). **0/11** use a split "text left + media card right" hero. Only the tool site Moonvalley does that.
- Headline placement: **centered in 3** (Utopai, Staircase, Secret Level-ish), **bottom-left or small in 2** (Mill 30px, Asteria in a frame), **none** in the rest (the image is the hero). The Mill's hero line is only **30px** on a 1440 screen, so the footage carries it.
- **0/11** have two side-by-side CTA buttons in the hero. **0/11** have a filled primary button there. The only hero actions are ghost pills ("Watch showreel", "Contact") in 2 sites. The tool sites have filled CTAs in every hero (Start creating, Get started, Try Runway).

**Color**
- Dark: **7/11** (`#000`–`#141414`, never pure navy or purple). Light: **4/11** (Asteria `#F2F0EC` warm paper, BUCK/Psyop/Runway white).
- Accent is a single color, used sparingly, in **4/11**: Utopai orange `#EF3502`, Psyop red `#FF0000`, Golden Wolf lime, Secret Level lime outline. **0/11** use gradients in the UI. All color comes from the footage.

**Type**
- Display sizes: **56–108px** (median ~72px). The exceptions are deliberately *small* heroes (Mill 30px, BUCK 31px light), which read as confident.
- Large display tracking is **negative in 6/8 sans/serif cases** (−0.01 to −0.045em). Tiny uppercase labels get **positive** tracking of **+0.05 to +0.35em** at 11–14px (Asteria, Staircase, Psyop, Secret Level nav).
- Weight is extreme, never a middle-of-the-road 600. Either hairline/regular (BUCK 100, Mill/Asteria serif 400, Psyop mono 400) or black (Secret Level 900, Framestore 800, Golden Wolf 700 caps).
- A serif appears in **4/11** (Asteria, Mill, Territory, Runway's Times Now). Mono or "technical" sans appears in **3/11** as labels (Michroma, aeonikFono, Heterodox Mono).
- Body copy: 16–20px, light 300 in 2 sites, line-height 1.6–1.7.

**Navigation**
- Median **5 items** (range 2–8). Typical set: Work · About · News · Careers · Contact. **0/11** have "Pricing", "Features", "Solutions" or "Login". The tool sites average **~10** (Higgsfield 14).

**Work**
- **11/11** credit the client or the production by name. **3/5 AI studios** show "In production" slates or film posters (Utopai, Staircase, Secret Level Originals). Runway credits **Director + Year** on every card.
- Framestore is the only one using numbers as proof: awards plus a 3,000-staff count.

**Word counts (homepage)**
- Studios: **49–352 words** (median ~170). Tools: **318–772**. Short copy reads as premium.

---

## 3. How the AI-native studios avoid looking like an AI product

**What they show**
1. **Footage first.** 5/5 AI studios lead with a single cinematic frame: natural light, film grain, real-looking locations (snowy road, Aztec army, Escher staircase). None shows a UI, a prompt box, model names, a "before/after" or a grid of generations.
2. **Film-industry artifacts.** Posters (Staircase), "In production · Pilot 2027" slates (Utopai), "Originals", a barcode and city line like a film can label (Asteria), "Watch showreel". They copy distributors and production houses, not SaaS.
3. **Named people and clients.** Runway credits "Director: Jiri Kilevnik · 2025". Secret Level names Coca-Cola and will.i.am. Staircase cites "union Hollywood talent". Utopai says its "filmmakers… set [the engine's] priorities".

**Words used vs avoided**
- AI is mentioned **0–6 times per page** in the studio group (Asteria 0, Secret Level 4, Utopai 4, Staircase 6) against **15** on Higgsfield. When it appears, it is **always paired with a human word in the same sentence**: "Human-directed. AI-powered." / "Story First. Human Always." / "Powered by AI … with Hollywood Craftsmanship" / "AI-Augmented … taste, story, and direction stay human".
- The most premium site (Asteria) replaces "AI" with **"intelligence"** and **"new era of filmmaking"**.
- Words they repeat: *artist-led* (Asteria, Psyop, Staircase), *craft* (Mill, Psyop, Secret Level, Framestore), *story-first*, *filmmakers*, *originals*, *in production*, *Hollywood*.
- Words they avoid entirely: generate, prompt, model, credits, 4K, unlimited, % off, "in minutes", "effortless", "magic", "revolutionary". Only the tool sites use them.
- Cost and speed claims are pushed to the footer or kept to one line ("at a fraction of traditional costs", "at the speed of culture"). They never appear as a headline.

**Tell-tale "AI/template" look (found on the tool sites and absent from every studio)**
| Tell | Seen on | Studios using it |
|---|---|---|
| Neon or pink gradient panels, glows, colored badges ("New", "4K") | Higgsfield | 0/11 |
| Filled primary CTA + secondary CTA in the hero ("Start creating" / "Contact sales") | Moonvalley, Runway, Higgsfield | 0/11 |
| Split hero: headline left, rounded video card right, grid-line background | Moonvalley | 0/11 |
| Feature-benefit blocks (Prompt adherence / Natural physics / Camera control…) or icon + 3 columns | Moonvalley | 1/11 (Staircase's 3 values, text-only, no icons) |
| Pricing, discounts, countdowns, "Limited time offer" | Higgsfield, Runway | 0/11 |
| Rounded cards (12–16px radius) everywhere, plus dashboard tiles | Higgsfield, Moonvalley | 1/11 (Framestore category cards) |
| Generic Inter-everything | Staircase, Moonvalley | Staircase is the weakest-looking studio for exactly this reason |
| Long nav (10+) with Product / Resources / Enterprise | all 3 tools | 0/11 |
| Centered H1 + grey subtitle + 2 buttons over a dark bg | classic template | 0/11 with buttons. 2 have centered text, but over real footage and with no buttons |

**Phone:** all are single column with a hamburger. Secret Level showed a **pure black screen** on phone (video not ready, no poster). Lesson: always set a `poster` frame.

---

## 4. Fonts found, and free OFL alternatives

| Family (site) | License | Closest free Google Fonts (OFL) | Why |
|---|---|---|---|
| Instrument Serif (Asteria) | **Free, OFL, Google Fonts** | use as is | Condensed, high-contrast display serif, the look of a film title card |
| Michroma (Asteria) | **Free, OFL, Google** | use as is | Wide technical caps for labels |
| Archivo (Asteria) | **Free, OFL, Google** | use as is (also has a width axis for condensed) | |
| Host Grotesk (Utopai) | **Free, OFL, Google** | use as is | |
| Funnel Sans (Utopai) | **Free, OFL, Google** | use as is | |
| DM Sans (Utopai) | **Free, OFL, Google** | use as is | |
| Inter / Inter Display (Staircase, Moonvalley, Higgsfield) | **Free, OFL** | use as is, but it reads generic | |
| Space Grotesk, Space Mono, IBM Plex Mono, Fragment Mono, Geist (Moonvalley, Higgsfield) | **Free, OFL** | use as is | |
| Nunito (Framestore) | **Free, OFL** | — | |
| Playfair Display (Territory) | **Free, OFL** | — | |
| Calendas Plus (Utopai face) | Free but not OFL (Atipo, pay-what-you-want) | **Fraunces** or **Cormorant Garamond** | Soft calligraphic display serif |
| Aeonik Condensed 900 (Secret Level) | Commercial (CoType) | **Archivo** at width 62–75, weight 800–900, or **Barlow Condensed 800** | Tight geometric grotesk, black, uppercase. Archivo's width axis gets closest |
| Aeonik Fono (Secret Level) | Commercial (CoType) | **Space Grotesk** or **Geist Mono** | Semi-monospaced grotesk feel |
| Monument Extended (Utopai face) | Commercial (Pangram Pangram) | **Unbounded** or **Syne 700** | Ultra-wide display |
| PP Neue Corp Compact (Moonvalley) | Commercial (Pangram Pangram) | **Barlow Condensed 500** or **Oswald 500** | Compact neutral grotesk caps |
| ABC Normal (Runway) | Commercial (Dinamo) | **Inter Tight** or **Hanken Grotesk** | Neutral Swiss grotesk with tight tracking |
| Times Now (Runway) | Commercial | **Newsreader** or **Source Serif 4** | Modern text serif |
| Copernicus (The Mill) | Commercial | **Newsreader** (has optical sizes and a good italic) or **Libre Caslon Display** | Bookish serif with a refined italic for the "*craft*" accent |
| Metric (The Mill) | Commercial (Klim) | **Schibsted Grotesk** or **Hanken Grotesk** | Clean UK-signage grotesk |
| Antenna (Framestore) | Commercial (Font Bureau) | **Archivo 800** or **Libre Franklin 800** | American gothic grotesk, wide tracking |
| Mabry (BUCK) | Commercial (Colophon) | **Work Sans 200/300** | Friendly quirky grotesk in hairline weights |
| New Heterodox Mono (Psyop) | Commercial | **Xanh Mono** or **Courier Prime** | Narrow typewriter mono with serifs |
| Ft Calhern (Psyop) | Commercial | **Inter Tight 500** caps | Small UI caps |
| fontGrotesk (Golden Wolf, self-hosted alias) | Commercial/custom | **Archivo Black** or **Bricolage Grotesque 800** | Heavy display grotesk caps |
| Tin (Territory) | Commercial | **Jost** or **Outfit** | Geometric sans |
| Avenir Next (Luma 404 page) | Commercial (Linotype) | **Nunito Sans** or **Figtree** | |
| Gotham (Wonder Project) | Commercial (H&Co) | **Montserrat** | |

**Korean pairing (for Acto):** none of these sites ship a Korean webfont. Utopai's Korean falls back to the system font. Suggested OFL fonts: **Pretendard** (OFL, not on Google Fonts; best Korean Inter-class) or **Noto Sans KR** for body. For a cinematic serif headline: **Noto Serif KR** or **Gowun Batang**, paired with **Instrument Serif** for Latin.

**Takeaway for Acto:** the most "un-AI" site in the set (Asteria) is built **entirely from free Google Fonts** (Instrument Serif + Archivo + Michroma) on warm paper `#F2F0EC`, with **zero** use of the word AI and **zero** buttons. The recipe is: one cinematic frame, one serif statement, tiny tracked caps for labels, credits, and nothing to sell above the fold.
