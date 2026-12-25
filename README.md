# Egypt, one trip at a time

A bilingual travel guide to Egypt: 52 landmarks across 16 governorates, seven dishes, seven activities and ten
practical guides, in English and Arabic, in a light and a dark theme.

It is a static site. Plain HTML, CSS and JavaScript, no framework, no build step, no database, no server code.
The pages are finished files: open one and it works.

Course project, Obour Institutes, Department of Information Technology.
Under the supervision of Eng. Ahmed Reda.

## Structure

```
egypt-guide/
  index.html            sends the reader to en/ or ar/ by browser language
  404.html              error page for the root
  en/                   68 pages, English
  ar/                   68 pages, Arabic, dir="rtl"
  assets/
    css/site.min.css    the only stylesheet, minified
    fonts/fonts.css     the 27 @font-face rules, woff2 only
    fonts/*.woff2       27 subsets: Latin, Latin extended, Arabic
    js/site.min.js      theme, menu, dropdown, landmark filters, pager
    img/                66 photographs at 480, 900 and 1400 px, WebP, plus the logo
    og/                 55 social preview images, 1200 x 630 JPEG
    data/landmarks.json the landmark inventory, both languages
  sitemap.xml
  robots.txt
  favicon.svg
  README.md
  LICENSE
```

Each language holds the same 68 pages: home, the landmark list, 52 landmark pages, food, activities, when to go,
getting around, where to stay, itineraries, practical information, photo credits, and a 404.

## How to open it

No build step. Either open `index.html` in a browser, or serve the folder:

```
python3 -m http.server 8000
```

and go to `http://localhost:8000/`. Serving it over HTTP is closer to how it will run once published, and it is
the only way to see the site at its own URLs rather than at `file://` paths.

The site needs no JavaScript to be read. The theme, the menu and the landmark filters use it; without it every
page is still complete and every link still works.

## Code formatting

Every page, the stylesheet and the script are formatted with Prettier: two-space indentation, one attribute
per line, lines no longer than 100 characters. The settings are in `.prettierrc.json`, and
`assets/data/landmarks.json` is left out through `.prettierignore` because it is generated data.

```
npx prettier --write .
npx prettier --check .
```

## Languages and themes

The two editions are generated from separate content, not translated at runtime. The Arabic pages declare
`lang="ar"` and `dir="rtl"`, mirror the layout, and use their own typefaces: Noto Kufi Arabic for headings, IBM
Plex Sans Arabic for text. The language switch is a real link that keeps the reader on the same page.

The theme is a `data-theme` attribute on the root element, stored in `localStorage`, with the operating system
preference as the default. Dark mode is a near-black gallery plate, not navy: the page is `#0F0D0A`, panels
(dropdown, notes, fields) are `#1A1611` to `#221C15`, hairlines are `#342E25`, body text is off-white
`#FCF8F0` and secondary text is `#D3C9B9`. Cards and the facts strip are outlined rather than filled, and the
hero photograph is dimmed and desaturated to a near-monochrome plate. The only warm colour in the interface is the keyboard
focus ring, `#C8412A`.

## The landmark data

`assets/data/landmarks.json` holds one row per landmark: slug, English and Arabic name, governorate, category
(both languages), the two page URLs, the 480 px image, and a one-line summary. 52 rows, 16 governorates, 8
categories. The pages themselves are static HTML; this file is the inventory in a form a script or a spreadsheet
can read.

## Photographs and licences

Every photograph is a real file of the place it illustrates, from Wikimedia Commons, under a licence that allows
reuse. No stock images and no generated images.

`en/credits.html` and `ar/credits.html` list all 66 photographs (52 landmarks, 7 dishes, 7 activities) with the
author, the licence and a link to the source file. The hero photograph on the home page is credited on the
photograph itself. Licences used: CC BY-SA 4.0, CC BY-SA 3.0, CC BY-SA 2.0, CC BY 4.0, CC0 and public domain.

The four typefaces, Instrument Serif, Manrope, Noto Kufi Arabic and IBM Plex Sans Arabic, are under the SIL Open
Font Licence.

## Accessibility

- A skip link to the main content on every page, visible on keyboard focus.
- A 2px focus ring in the one accent colour, never removed.
- The navigation menu opens from the keyboard, closes on Escape, and returns focus to its button.
- `lang` and `dir` on every document, and `lang="ar"` on Arabic names inside English pages.
- Alternative text on every image that describes the place, not the file name.
- Body text at 4.5:1 contrast or better in both themes, checked against the tokens, not by eye.

## Performance

- One stylesheet, one font-face sheet, one script, all minified.
- Images at 480, 900 and 1400 px with `srcset` and `sizes`, so a phone downloads the small file.
- The hero image loads eagerly with high priority; every other image is lazy.
- Width and height on every image, so the page does not shift while loading.
- woff2 only, subset per script, `font-display: swap`.
- No framework and no runtime dependency: the heaviest page is the landmark list, and it is one HTML file.

## Publishing

The site is live at <https://mohamedkhaledcs.github.io/egypt-travel-guide/> and the repository is
<https://github.com/mohamedkhaledcs/egypt-travel-guide>.

GitHub Pages serves it straight from the repository: the `main` branch, the root folder, no build step and no
Jekyll. What is committed is what is served, so a change goes live when it is pushed. Every internal link is
relative, which is what lets the site sit under the `/egypt-travel-guide/` path rather than at a domain root.

`canonical`, the three `hreflang` links, `og:url`, the Open Graph image URLs, the JSON-LD `url` and every entry in
`sitemap.xml` and `robots.txt` use that address. If the repository is ever renamed or moved to its own domain,
those are the strings to change.

Two notes on the host:

- The 404 pages are plain files. GitHub Pages serves `404.html` from the root automatically; the two language
  copies are there for a host that serves them per folder.
- `assets/og` is 7.7 MB of JPEG. It can be compressed further, or cut to the pages that are actually shared.

## Licence

MIT, 2026, Mohamed Khaled Mohamed Abdelgawad: see `LICENSE`. The code and the text are covered. The photographs
are not: each keeps its own licence, as credited on the landmark page where it appears and on the credits page of
each language. The four typefaces are under the SIL Open Font Licence.
