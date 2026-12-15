# VIVO internal tool design guide (for AI agents)

Use this guide when you build a single-file HTML tool for VIVO. It captures the look of the Change Activity Map and Bid Resource Map: purple header band, white VIVO logo, rounded cards, pill tabs, department colours and a light and dark theme. Copy it. Do not reinterpret it.

## Start here

1. Copy `starter.html` (or `src/starter.template.html` plus `build.py`). It already has the tokens, header, tabs, tile, card, chip, pill, bar and footer.
2. Keep the `:root` token block exactly as it is. Style everything with the tokens, never with new hex values.
3. Build your tool inside `<main>`. Reuse the component classes below before inventing new ones.
4. Run the checklist at the end.

Files in this folder:

| File | Purpose |
|---|---|
| `starter.html` | Ready-made page to copy. Opens offline. |
| `src/starter.template.html` | Same page with a `/*LOGO*/` placeholder for the logo. Edit this one. |
| `build.py` | Inlines the logo into the template and writes `starter.html`. |
| `assets/vivo-logo-mask.png` | 600 x 173 transparent PNG of the VIVO wordmark. Used as a CSS mask so it can be any colour. |

For a full worked example (tabs, Gantt, filters, drawer, import and export) see `../change-activity-map/src/template.html`. For a second example see `../bid-resource-map/src/template.html`.

## Hard rules

- **One self-contained HTML file.** No CDN links, no web fonts, no network calls. These tools run offline on work laptops. Inline any library (for example SheetJS for Excel import and export) and the logo as a base64 data URI.
- **Sentence case** for headings, buttons, tabs and labels ("Clash overview", not "Clash Overview"). The exception is when the user has asked for specific capitalisation, for example "Business Areas Impacted". Follow the user's wording exactly.
- **British English** (`lang="en-GB"`, "colour", "organisation", dates as `29 Jan 2027` or `dd/mm/yyyy`).
- **Marines red (`--clash`) is reserved for problems:** clashes, shortfalls, errors. Never use it for decoration or for a normal category.
- **Purple is the brand.** Use `--brand` for the header band and selected states. Do not introduce other accent colours.
- **Both themes must work.** Every colour comes from a token, and each token is redefined for dark mode. Check both before you finish.
- **Plain language.** Write for executives. Explain what a chart shows in one or two sentences under its heading. No jargon, no developer wording.
- **No placeholder or invented data in the final tool.** If you ship example data, say so in a banner (`.banner`) and give the user a way to clear it.
- **Respect the user's decisions.** If they say they prefer the original design, keep it.

## Brand and colour

Light theme values (dark values are in the starter):

| Token | Light | Use |
|---|---|---|
| `--brand` / `--ink` | `#84329B` Brave purple | Header band, selected tab, selected chip, primary buttons |
| `--brand-text` | `#84329B` (dark: `#d3a4e0`) | Purple text on white or dark surfaces, big numbers |
| `--brand-soft` | `#f1e7f5` | Soft purple fills |
| `--bg` | `#f8f8f6` | Page background (warm off-white) |
| `--surface` | `#ffffff` | Cards, tiles, inputs |
| `--raised` | `#f3f2f0` | Group headers, hover fills |
| `--fg` | `#101820` | Main text |
| `--muted` | `#555b62` | Secondary text, labels |
| `--faint` | `#8a8d8f` | Tertiary text |
| `--line` / `--line-soft` | `#e4e3e1` / `#eeedeb` | Borders |
| `--clash` | `#ef3340` Marines red | Problems only |
| `--clash-soft` / `--clash-fg` | `#fde3e6` / `#7a0f1a` | Red tinted fills and their text |
| `--note-bg` / `--note-fg` | `#efe9d8` / `#4a3f1f` | Info banners |

### Category colours (departments, teams, phases)

Eleven colours, `--d0` to `--d10`, each with a matching text colour `--df0` to `--df10` for text sitting on a solid fill. Assign them in order, one per category, and keep the same category on the same colour everywhere in the tool.

| | Token | Light | Name |
|---|---|---|---|
| 0 | `--d0` | `#002855` | Air Force navy |
| 1 | `--d1` | `#005151` | Army green |
| 2 | `--d2` | `#84329b` | Brave purple |
| 3 | `--d3` | `#00a7b5` | Navy teal |
| 4 | `--d4` | `#84754e` | Olive |
| 5 | `--d5` | `#5a7db0` | Blue |
| 6 | `--d6` | `#8a8d8f` | Grey |
| 7 | `--d7` | `#8b634b` | Brown |
| 8 | `--d8` | `#5fa39a` | Soft teal |
| 9 | `--d9` | `#101820` | Black |
| 10 | `--d10` | `#b27dc3` | Light purple |

Apply a category colour by setting a local variable, then use it:

```html
<div class="bar" style="--c:var(--d1)">...</div>
```

```js
// pick the colour for category number i
const cv = i => `--c:var(--d${i % 11});--cf:var(--df${i % 11})`;
```

### Heat scale (counts, intensity, load)

`--h0` to `--h5` runs from near white to deep purple, with `--hfg` as the text colour for the light end. Use white text on `--h4` and `--h5`. Use it for "how many at once" cells and similar. Do not use red for intensity.

### Tints

For soft fills use `color-mix` with the surface, for example `color-mix(in srgb,var(--c) 24%,transparent)` for a bar fill, or `color-mix(in srgb,var(--c) 22%,var(--surface))` for a faded version of a category colour.

## Typography

- Font stack: `"Codec Pro","Codec Cold","Segoe UI",system-ui,-apple-system,Roboto,"Helvetica Neue",Arial,sans-serif` (the `--font` token). Codec Pro is VIVO's brand font and is used if installed. Segoe UI is the specified internal fallback. Do not load web fonts.
- Body 14px, line-height 1.45. Small labels 12px. Page title 18px bold with `letter-spacing:-.01em`. Card headings 18px. Big tile numbers 19px bold in `--brand-text`.
- Always add `font-variant-numeric:tabular-nums` (class `.num`) to numbers that line up.

## Logo

The logo is a CSS mask, so one PNG works in white on the purple band and in purple in the footer.

```css
.logo{display:block;height:26px;aspect-ratio:600/173;color:#fff;flex:none;background:currentColor;
  -webkit-mask:url(DATA_URI) center/contain no-repeat;mask:url(DATA_URI) center/contain no-repeat}
footer .logo{height:14px;color:var(--brand-text)}
```

```html
<span class="logo" role="img" aria-label="VIVO"></span>
```

- Header: 26px tall, white, on the purple band, followed by a 1.5px white-60% vertical divider and the tool title.
- Footer: 14px tall, `--brand-text`, followed by the strapline "Built for Change".
- Never stretch, recolour with a gradient, outline, rotate or add effects. Do not redraw it. Use `assets/vivo-logo-mask.png` and keep the aspect ratio.
- To embed it, base64 encode the PNG and swap it in for the `/*LOGO*/` placeholder (that is what `build.py` does).

## Layout and components

**Header band (`header > .bar1`).** Sticky, full width, `#84329b` background, white text, 12px 20px padding, flex row that wraps: logo, divider and title with a small subtitle line, pill tabs, spacer (`.sp`), action buttons. Subtitle is 12px at 85% white.

**Pill tabs (`.tabs`).** A capsule with a translucent white fill and 35% white border. Buttons are white text. The selected one is a white pill with purple text. Use `aria-pressed` for state. Use tabs for top-level views, not for filters.

**Buttons (`.btn`).** In the header: transparent with a 60% white border. Primary (`.btn.pri`): white fill, purple text. Elsewhere: `--surface` fill, `--line` border, 8px radius, bold. Primary on a white page is `--ink` fill with white text.

**Chips (`.chip`).** Small capsule toggles for filters and options. Selected is purple fill, white text (`aria-pressed="true"`). Use for on/off filters and single choices.

**Tiles (`.tile`).** Headline stats: white, 1px border, 10px radius, a 19px purple value on top, a 12px grey caption below. Put them in a wrapping flex row (`.tiles`) at the top of a view.

**Cards (`.card`).** White, 1px `--line` border, 10px radius, 14px padding. An 18px heading, then a one or two sentence explanation, then the content.

**Pills (`.pill`).** 10px bold uppercase tags with a 1px border and 4px radius for statuses like COMMS or TRAINING. Colour them with `--comms` (green) or `--training` (purple), or `--clash` for problems.

**Group headers (`.group-head`).** A `--raised` strip with a coloured square (10px, 3px radius) in the category colour, the bold category name, and a muted count.

**Bars (`.bar`).** 24px tall, 7px radius, fill is the category colour at 24% and a 1.5px inset outline in the full colour. For clash markers use a 9px `--clash` dot on the bar's top-right corner with a 2px `--surface` border.

**Charts.** Stack by category using the `--d` colours in a fixed order. Show totals above bars. Light dashed gridlines. Axis labels in 12px bold, with the year in muted text after the first month and each January. Keep a legend under the chart that lists only what is shown.

**Banner (`.banner`).** Full-width `--note-bg` strip for notices such as "Showing example data".

**Drawer.** A sticky right-hand panel: `--surface`, 10px radius, `--shadow`, 18px padding, 400px max width, with a 28px close button top right. Use for details on click.

**Footer.** Small purple logo, then "Built for Change", in 12px muted text.

## Interaction patterns

- Clicking a chart label, bar or list item should do something useful (filter, zoom, open the drawer). Make clickable things look clickable (hover fill, pointer cursor).
- A filter that is on must be visibly on (selected chip). Always give a way back ("Whole period", "Clear").
- Persist small view choices in `localStorage` inside try/catch. The page must work if storage is blocked.
- Importing from or exporting to Excel is common. Match columns by their heading text, not by letter. Report what was loaded and list any rows that could not be read, in plain language.
- Keyboard and screen reader basics: real `<button>`s, `aria-pressed` for toggles, visible `:focus-visible` outline (white on the purple band), `aria-label` on the logo and on icon-only buttons.

## Dark mode

Dark mode is automatic (`prefers-color-scheme`) and can be forced with `data-theme="dark"` or `"light"` on `<html>`. A "Light / dark" button in the header flips it (see the script in `starter.html`). Dark mode changes: background `#101820`, surfaces `#18222d`, text `#f2f3f4`, purple text `#d3a4e0`, and lighter versions of the category colours. Do not hard-code a colour that only works in one theme. The purple header band stays purple in both.

## Checklist before you hand it over

- [ ] One `.html` file, opens by double-click, works with no internet.
- [ ] Only tokens used for colour. No stray hex values except the purple band (`#84329b`) and white on it.
- [ ] Red is used only for problems.
- [ ] Header band with white logo, divider, title and subtitle. Footer with purple logo and "Built for Change".
- [ ] Sentence case and British English throughout, apart from wording the user specified.
- [ ] Looks right in light and dark. Take a screenshot of each.
- [ ] Looks right at about 1500px wide and at about 900px wide. The header may wrap but nothing overflows.
- [ ] Every filter or toggle has a visible on state and a way to reset it.
- [ ] Any example data is labelled as such.
- [ ] No console errors on load or when clicking through each tab.

## Rebuilding the starter

```bash
python3 build.py   # writes starter.html from src/starter.template.html and assets/vivo-logo-mask.png
```
