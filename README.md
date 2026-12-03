# Hervé Gilles — Composer · Pianist

A premium, multi-page portfolio website for **Hervé Gilles**, French composer, music creator and pianist (110K+ YouTube subscribers).
Built as a fast, fully static site that deploys directly to **GitHub Pages**. No backend, no build step.

> Design brief: *a concert hall at night — a black grand piano, candlelight, gold leaf.*

## Pages

| Page | Purpose |
|---|---|
| `index.html` | Cinematic hero, animated stats, about teaser, featured video, latest music, philosophy quote, "Voice & Commitment" teaser, gallery strip, social links, CTA |
| `about.html` | "The Man Behind the Music": philosophy, composing method, YouTube journey, French roots, process, values, timeline (1,200+ words) |
| `music.html` | The 21 featured pieces ("Piece I" to "Piece XXI") with mood filters |
| `videos.html` | Cinematic gallery of all 21 videos with category filter and click-to-load players |
| `journey.html` | "A Life in Music and Conviction": alternating timeline and counters |
| `voice.html` | "Voice & Commitment": civic, democratic-socialist perspective, written with balance |
| `gallery.html` | Masonry gallery with keyboard-friendly lightbox |
| `press.html` | Achievements, audience praise, testimonial slots, media kit |
| `contact.html` | Contact form, booking info, FAQ accordion |
| `404.html` | On-brand error page |

## Design system

**Colour palette** (CSS variables in `assets/css/style.css`)

| Token | Hex | Role |
|---|---|---|
| `--ebony` | `#0B0B0D` | main dark |
| `--midnight` | `#10151F` | deep navy surfaces |
| `--velvet` | `#2A0F1A` | burgundy accent surfaces |
| `--gold` / `--champagne` | `#C9A227` / `#E6D3A3` | accents, lines, buttons |
| `--ivory` | `#F5F0E6` | text on dark |
| `--muted` | `#A8A292` | secondary text |

**Gradients:** `--gold-grad` (headings, buttons, hairlines), `--rose-grad`, `--royal-grad` (ebony → midnight → velvet),
plus gradient glass cards, gradient section surfaces and soft gold/rose/blue glow orbs.

**Typography:** Cormorant Garamond (headings), Inter (body, small-caps labels), Pinyon Script (signature moments). Loaded from Google Fonts.

**Motion:** page-load fade, scroll reveal (IntersectionObserver), animated counters, Ken Burns hero, gold hover glows.
Everything respects `prefers-reduced-motion`.

## Tech stack and what each part does

| Technology | Used for |
|---|---|
| HTML5 (semantic landmarks) | Structure, skip link, one `<h1>` per page, ARIA labels |
| CSS3 (custom properties, grid, backdrop-filter) | Theme, gradients, glassmorphism, responsive layout |
| Vanilla JavaScript (ES6+) | Shared header/footer, active nav, reveal, counters, filters, lightbox, forms |
| Bootstrap 5.3.3 (CDN) | Grid, collapsing navbar, accordion |
| Bootstrap Icons 1.11.3 (CDN) | Icons |
| Google Fonts (CDN) | Typography |
| YouTube (`youtube-nocookie.com`) | Embeds, loaded only after a click (faster and more private) |
| Pillow (Python, optional) | `tools/make_placeholders.py` generates placeholder photos |

## Project structure

```
index.html  about.html  music.html  videos.html  journey.html
voice.html  gallery.html  press.html  contact.html  404.html
assets/
  css/style.css        all custom styles, organised in numbered sections
  js/main.js           navbar/footer injection, reveal, counters, filters, lightbox, forms
  js/videos.js         the single list of 21 videos (edit titles here)
  images/              1.jpg ... 20.jpg + logo.svg, logo-footer.svg, favicon.svg
tools/                 optional Python helpers (page generator, placeholder images)
.nojekyll              tells GitHub Pages to serve files as-is
```

## How to edit

- **Video titles, moods, descriptions:** `assets/js/videos.js`. Pages update automatically.
- **Nav links, social links, footer:** the top of `assets/js/main.js`. One edit changes every page.
- **Colours:** the `:root` block at the top of `assets/css/style.css`.
- **Photos:** replace files in `assets/images/` keeping the same names (`1.jpg` to `20.jpg`).
- **Contact form:** on `contact.html` set `data-endpoint` to a Formspree URL, or `data-email` for a `mailto:` fallback.

## Images

The repository ships with **generated placeholder photos** (dark gradients with piano keys, each labelled with its file name) so the site looks complete immediately. Replace them with real photos of the same name. Only `.jpg` is used.

| File | Where it is used | Recommended size |
|---|---|---|
| `1.jpg` | Home hero (main portrait), social preview (`og:image`) | 1920 × 1080 (landscape) |
| `2.jpg` | Home about teaser, About portrait | 1200 × 1500 (portrait 4:5) |
| `3.jpg` | Home page background, Videos hero, About YouTube section | 1920 × 1080 |
| `4.jpg` | About page background and hero | 1920 × 1080 |
| `5.jpg` | Music page background, Home "Voice" teaser | 1600 × 2000 or 1920 × 1080 |
| `6.jpg` | Music hero, Videos page background, About philosophy | 1920 × 1080 |
| `7.jpg` | Journey background, About philosophy overlap, Journey intro | 1600 × 1066 |
| `8.jpg` | Voice page background, Journey hero, Home overlap | 1920 × 1080 |
| `9.jpg` | Gallery background, Home gallery strip, Videos band, Journey | 1600 × 1066 |
| `10.jpg` | Press background, Voice hero and portrait, Journey band | 1600 × 1066 |
| `11.jpg` | Contact background, Voice band, Home gallery strip | 1600 × 1066 |
| `12.jpg` | 404 background, Gallery hero, Home gallery strip | 1920 × 1080 |
| `13.jpg` | Home quote band, Press hero | 1920 × 1080 |
| `14.jpg` | About overlap, Press band, Gallery band | 1600 × 1066 |
| `15.jpg` | Contact hero, About overlap | 1600 × 1066 |
| `16.jpg` | Home CTA band, About quote band, Contact band | 1920 × 1080 |
| `17.jpg` | About "What his music makes you feel" band | 1920 × 1080 |
| `18.jpg` | About civic section and closing band | 1920 × 1080 |
| `19.jpg` | Music quote band, About listening guide | 1920 × 1080 |
| `20.jpg` | Music YouTube CTA band | 1920 × 1080 |

All 20 images also appear in `gallery.html`.
General guidance: hero and backgrounds 1920 px wide, gallery images 1200 to 1600 px, JPEG quality 75 to 85, ideally under 400 KB each.
Only use photos you own or that are licensed for web use.

## Placeholders to complete

Every unknown fact is marked `[ADD: ...]`. Nothing biographical was invented. To list them all:

```
grep -rn "\[ADD" *.html assets/js/videos.js
```

## Deploy to GitHub Pages

1. Create a new GitHub repository and upload the **contents** of this folder (so `index.html` sits at the repository root).
2. Open **Settings > Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then **Save**.
4. After a minute the site is live at `https://YOUR-USERNAME.github.io/REPOSITORY-NAME/`.
5. Replace `[ADD: your-github-username]` and `[ADD: repo-name]` in the `canonical` and `og:url` tags (or regenerate pages with `python3 tools/build_pages.py` after editing `SITE` at the top of that script).

All paths are relative (no leading slash), so the site works on a project URL such as `/repo-name/`.

## Accessibility and SEO

Skip link, semantic landmarks, visible focus states, keyboard-operable navbar and lightbox, `prefers-reduced-motion` support, unique titles and descriptions, Open Graph tags, and JSON-LD (`Person`) on the home page.

## Notes

- Videos are not shown as thumbnails; each uses a styled click-to-load player.
- The "Voice & Commitment" page presents values and themes only. It contains no invented quotes or positions and no attacks on named individuals.
- Logos use Georgia as a fallback inside SVG. For exact Cormorant lettering, convert the text to outlines in Inkscape or Figma.
- A 180 × 180 PNG `apple-touch-icon` can be exported from `favicon.svg` later for best iOS results.

© 2026 Hervé Gilles. All rights reserved.
