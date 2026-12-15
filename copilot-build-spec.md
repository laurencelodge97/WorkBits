# Build specification: AWE structure and services map

Give this whole document to Copilot together with the bid documents. It describes a finished single-file HTML tool in full, so Copilot can write it from scratch and fill it with data taken from the bid documents.

Optional backup: `awe-structure-map-source.txt` is a plain-text copy of the finished source code. If Copilot can open text files, attach it as well and tell Copilot to copy it exactly and only replace the data block.

---

## 0. Your task

You are building one self-contained HTML file for a bid team preparing a contract with the Atomic Weapons Establishment (AWE). The file is a working tool for mapping the structure of the AWE organisation and the service lines each part of it is responsible for. A team will later edit it live in a workshop.

You have two jobs:

1. **Build the tool** exactly as specified in sections 1 to 11.
2. **Fill it with data** extracted from the bid documents, following section 12.

### How to deliver it

- You cannot attach files, so **write the complete HTML in your reply**, inside code blocks. Write all of it. Do not summarise, abbreviate, skip sections or write "rest unchanged".
- If one code block is too long, split it into exactly three consecutive blocks, labelled "Part 1 of 3", "Part 2 of 3" and "Part 3 of 3". Part 1 ends at the end of the `<style>` element. Part 2 runs from `</head>` to the end of the `<script id="awe-data">` element. Part 3 is the main `<script>`, ending with `</html>`. Joined end to end, with nothing added, they must form one valid file.
- After the code, give the short summary described in section 12.

---

## 1. Hard rules

- One file. No external links, no CDN, no web fonts, no images, no network calls. It must work when double-clicked offline.
- Plain HTML, CSS and JavaScript only. No libraries.
- British English (`lang="en-GB"`, "organisation", "colour"). Sentence case for headings, buttons, tabs and labels ("Add area", not "Add Area").
- Style every colour with the CSS variables in section 2. The only literal colours allowed are the purple header band `#84329b` and white on it, as in the supplied CSS.
- Red (`--clash`) is only for problems. In this tool the only problem is a service line with no lead team.
- Both light and dark themes must work. Dark mode follows the system setting and can be switched with a button.
- Do not invent data. The finished file contains only what the bid documents say.

---

## 2. Design: use this CSS exactly

This is the complete stylesheet. Put it inside one `<style>` element in the `<head>`. Copy it exactly, character for character. The first block is the design token set and must not be altered. The logo is plain text (the word VIVO in heavy type) because no image can be embedded here.

```css
/* VIVO internal tool starter. Tokens first, then components. See README.md for the rules. */
:root{
  --brand:#84329B; --brand-text:#84329B; --brand-soft:#f1e7f5;
  --bg:#f8f8f6; --surface:#ffffff; --raised:#f3f2f0; --fg:#101820; --muted:#555b62; --faint:#8a8d8f;
  --line:#e4e3e1; --line-soft:#eeedeb; --ink:#84329B; --ink-fg:#ffffff; --focus:#84329B;
  --clash:#ef3340; --clash-soft:#fde3e6; --clash-fg:#7a0f1a;
  --note-bg:#efe9d8; --note-fg:#4a3f1f;
  --h0:#f3f2f0; --h1:#eddcf2; --h2:#d7b3e2; --h3:#b878cd; --h4:#84329b; --h5:#55196b; --hfg:#3d1049;
  --d0:#002855; --df0:#fff; --d1:#005151; --df1:#fff; --d2:#84329b; --df2:#fff; --d3:#00a7b5; --df3:#101820;
  --d4:#84754e; --df4:#fff; --d5:#5a7db0; --df5:#101820; --d6:#8a8d8f; --df6:#101820; --d7:#8b634b; --df7:#fff;
  --d8:#5fa39a; --df8:#101820; --d9:#101820; --df9:#fff; --d10:#b27dc3; --df10:#101820;
  --shadow:0 10px 40px rgba(16,24,32,.18); --radius:10px;
  --font:"Codec Pro","Codec Cold","Segoe UI",system-ui,-apple-system,Roboto,"Helvetica Neue",Arial,sans-serif;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --brand-text:#d3a4e0; --brand-soft:#2a1d32;
  --bg:#101820; --surface:#18222d; --raised:#1e2a36; --fg:#f2f3f4; --muted:#a4acb4; --faint:#6f7a85;
  --line:#2b3947; --line-soft:#223040; --focus:#d3a4e0;
  --clash-soft:#4a1d25; --clash-fg:#ffd5d9; --note-bg:#3a3422; --note-fg:#eadfb8;
  --h0:#1e2a36; --h1:#35243d; --h2:#5b3569; --h3:#8d4aa6; --h4:#a95cc2; --h5:#c47fdc; --hfg:#f3e3f8;
  --d0:#4f86c6; --d1:#3fa39a; --d2:#b568cc; --d3:#00a7b5; --d4:#c2ab6f; --d5:#86a6d6; --d6:#a3a6a8; --d7:#c08a6b; --d8:#86c4bb; --d9:#c9cdd1; --d10:#d3a4e0;
  --df0:#101820; --df1:#101820; --df2:#101820; --df3:#101820; --df4:#101820; --df5:#101820; --df6:#101820; --df7:#101820; --df8:#101820; --df9:#101820; --df10:#101820;
  --shadow:0 10px 40px rgba(0,0,0,.6); color-scheme:dark}}
:root[data-theme="dark"]{
  --brand-text:#d3a4e0; --brand-soft:#2a1d32;
  --bg:#101820; --surface:#18222d; --raised:#1e2a36; --fg:#f2f3f4; --muted:#a4acb4; --faint:#6f7a85;
  --line:#2b3947; --line-soft:#223040; --focus:#d3a4e0;
  --clash-soft:#4a1d25; --clash-fg:#ffd5d9; --note-bg:#3a3422; --note-fg:#eadfb8;
  --h0:#1e2a36; --h1:#35243d; --h2:#5b3569; --h3:#8d4aa6; --h4:#a95cc2; --h5:#c47fdc; --hfg:#f3e3f8;
  --d0:#4f86c6; --d1:#3fa39a; --d2:#b568cc; --d3:#00a7b5; --d4:#c2ab6f; --d5:#86a6d6; --d6:#a3a6a8; --d7:#c08a6b; --d8:#86c4bb; --d9:#c9cdd1; --d10:#d3a4e0;
  --df0:#101820; --df1:#101820; --df2:#101820; --df3:#101820; --df4:#101820; --df5:#101820; --df6:#101820; --df7:#101820; --df8:#101820; --df9:#101820; --df10:#101820;
  --shadow:0 10px 40px rgba(0,0,0,.6); color-scheme:dark}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--fg);font:14px/1.45 var(--font);-webkit-font-smoothing:antialiased}
button,input,select,textarea{font:inherit;color:inherit}
button{cursor:pointer}
:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.num{font-variant-numeric:tabular-nums}
.hidden{display:none!important}

/* Purple header band: logo, divider, title, pill tabs, actions */
header{position:sticky;top:0;z-index:30}
.bar1{background:#84329b;color:#fff;display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;padding:12px 20px}
.logo{display:block;height:26px;line-height:26px;font-size:28px;font-weight:800;letter-spacing:.04em;color:#fff;flex:none}
h1{display:flex;align-items:center;gap:16px;font-size:18px;margin:0;font-weight:700;letter-spacing:-.01em}
h1 .ttl{display:block;padding-left:16px;border-left:1.5px solid rgba(255,255,255,.6)}
h1 small{display:block;font-size:12px;font-weight:500;color:rgba(255,255,255,.85);letter-spacing:0;margin-top:1px}
.tabs{display:inline-flex;max-width:100%;overflow-x:auto;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:3px;gap:2px}
.tabs button{border:0;background:transparent;border-radius:999px;padding:6px 14px;font-weight:600;color:#fff;white-space:nowrap}
.tabs button[aria-pressed="true"]{background:#fff;color:#84329b}
.sp{flex:1}
.btn{border:1px solid rgba(255,255,255,.6);background:transparent;color:#fff;border-radius:8px;padding:7px 12px;font-weight:600;display:inline-flex;gap:6px;align-items:center}
.btn:hover{background:rgba(255,255,255,.16)}
.btn.pri{background:#fff;color:#84329b;border-color:#fff}
.bar1 :focus-visible{outline-color:#fff}

/* Page */
main{padding:16px 20px;display:grid;gap:14px}
.banner{background:var(--note-bg);color:var(--note-fg);padding:7px 20px;font-size:13px}
.tiles{display:flex;flex-wrap:wrap;gap:10px}
.tile{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:8px 14px;min-width:150px}
.tile b{display:block;font-size:19px;color:var(--brand-text);line-height:1.25}
.tile span{color:var(--muted);font-size:12px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:14px}
.card h3{margin:0;font-size:18px}.card p{margin:6px 0 10px}
.chip{border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:4px 12px;font-weight:600;font-size:13px}
.chip:hover{background:var(--raised)}
.chip[aria-pressed="true"]{background:var(--ink);color:var(--ink-fg);border-color:var(--ink)}
.pill{font-size:10px;font-weight:700;border-radius:4px;padding:0 6px;line-height:16px;letter-spacing:.04em;color:var(--brand-text);border:1px solid var(--brand-text)}
.group-head{display:flex;align-items:center;gap:8px;padding:6px 14px;background:var(--raised);border-top:1px solid var(--line);font-weight:700;font-size:12px}
.group-head .dot{width:10px;height:10px;border-radius:3px;background:var(--c)}
.bar{display:flex;align-items:center;height:24px;border-radius:7px;padding:0 8px;font-weight:600;font-size:12px;background:color-mix(in srgb,var(--c) 24%,transparent);box-shadow:inset 0 0 0 1.5px var(--c)}
footer{padding:8px 20px 28px;color:var(--muted);font-size:12px;display:flex;align-items:center;gap:12px}
footer .logo{height:14px;line-height:14px;font-size:15px;color:var(--brand-text)}
/* AWE structure map */
main{grid-template-columns:minmax(0,1fr)}
main>*{min-width:0}
.banner{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.banner .abtn{padding:3px 10px}
.abtn{border:1px solid var(--line);background:var(--surface);color:var(--fg);border-radius:8px;padding:6px 12px;font-weight:600;display:inline-flex;gap:6px;align-items:center}
.abtn:hover{background:var(--raised)}
.abtn.pri{background:var(--ink);color:var(--ink-fg);border-color:var(--ink)}
.abtn.pri:hover{filter:brightness(1.1)}
.abtn:disabled,.btn:disabled{opacity:.45;cursor:default}
.frow{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;margin-top:8px}
.frow:first-of-type{margin-top:0}
.lbl{font-weight:700;font-size:12px;color:var(--muted);min-width:96px}
select,input[type=text],textarea{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:6px 8px;color:var(--fg);max-width:100%}
textarea{width:100%;min-height:64px;resize:vertical}
input[type=text]{width:100%}
.frow select{width:auto;min-width:200px}
.tile.bad{background:var(--clash-soft);border-color:var(--clash)}
.tile.bad b{color:var(--clash-fg)}
.tile.bad span{color:var(--clash-fg)}
.site{font-size:11px;color:var(--muted);display:block}
.scopepill{font-size:10px;font-weight:700;border-radius:4px;padding:0 6px;line-height:16px;letter-spacing:.04em;color:var(--sc);border:1px solid var(--sc);white-space:nowrap;text-transform:uppercase}
.scopepill.sc-in{--sc:var(--d1)}.scopepill.sc-un{--sc:var(--d4)}.scopepill.sc-out{--sc:var(--d6)}
.scopepill.nolead{--sc:var(--clash);color:var(--clash-fg);background:var(--clash-soft)}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12px;color:var(--muted);align-items:center}
.legend i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px;background:var(--c)}
/* tree */
.treewrap{overflow-x:auto;padding:4px 0 8px}
.tree{display:flex;flex-direction:column;align-items:center;min-width:max-content}
.nodebox{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:6px 8px 6px 10px;min-width:180px;max-width:250px;position:relative}
.nodebox.root{background:var(--ink);color:var(--ink-fg);border-color:var(--ink);text-align:center;padding:9px 18px;cursor:pointer}
.nodebox.root .site{color:var(--ink-fg);opacity:.85}
.nodebox:not(.root){cursor:pointer}
.nodebox:not(.root):hover{background:var(--raised)}
.nodebox.sel{outline:2px solid var(--focus);outline-offset:1px}
.nodebox.dim{opacity:.35}
.nodebox.dragging{opacity:.5}
.nodebox.drop-in{box-shadow:0 0 0 2px var(--focus)}
.nodebox.drop-before{box-shadow:0 -4px 0 0 var(--focus)}
.nodebox.drop-after{box-shadow:0 4px 0 0 var(--focus)}
.nrow{display:flex;align-items:flex-start;gap:6px;justify-content:space-between}
.nbtn{border:0;background:transparent;padding:0;font-weight:700;font-size:13px;text-align:left;cursor:pointer}
.addc{border:1px solid var(--line);background:var(--surface);border-radius:6px;width:20px;height:20px;line-height:16px;padding:0;font-weight:700;color:var(--brand-text);flex:none;opacity:.5}
.nodebox:hover .addc,.addc:focus-visible{opacity:1}
.vline{width:2px;height:18px;background:var(--line)}
.divrow{display:flex;gap:16px;align-items:flex-start;border-top:2px solid var(--line)}
.divcol{display:flex;flex-direction:column;align-items:center;min-width:200px}
.divcol::before{content:"";width:2px;height:18px;background:var(--line)}
.divcol>.tn{width:100%}
.tn{display:flex;flex-direction:column}
.tn>.nodebox{border-left:4px solid var(--c)}
.tn>.nodebox.top{background:color-mix(in srgb,var(--c) 22%,var(--surface));box-shadow:inset 0 0 0 1.5px var(--c);border-left-width:1px;max-width:none}
.tn>.nodebox.top.drop-in{box-shadow:inset 0 0 0 1.5px var(--c),0 0 0 2px var(--focus)}
.kids{margin:6px 0 0 12px;padding-left:10px;border-left:2px solid var(--line);display:flex;flex-direction:column;gap:6px}
.chipwrap{display:flex;flex-wrap:wrap;gap:4px;margin-top:6px}
.sv{font-size:11px;font-weight:600;border-radius:5px;padding:1px 7px;border:1px solid var(--sc);color:var(--fg)}
.sv.sc-in{--sc:var(--d1)}.sv.sc-un{--sc:var(--d4)}.sv.sc-out{--sc:var(--d6)}
.sv.lead{background:color-mix(in srgb,var(--sc) 28%,transparent)}
.sv.sup{border-style:dashed}
.empty{text-align:center;padding:30px 10px;color:var(--muted)}
.empty .abtn{margin-top:10px}
/* tables */
.tw{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:13px}
th{text-align:left;font-size:12px;color:var(--muted);padding:6px 10px;border-bottom:1px solid var(--line);font-weight:700}
td{padding:6px 10px;border-bottom:1px solid var(--line-soft);vertical-align:top}
tr.clickrow{cursor:pointer}
tr.clickrow:hover td{background:var(--raised)}
td.num{text-align:right}
/* drawer */
#drawer{position:fixed;right:16px;top:84px;bottom:16px;width:min(400px,calc(100vw - 32px));background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);padding:18px;overflow:auto;z-index:40}
#drawer h3{margin:0 0 10px;font-size:18px}
.x{position:absolute;right:12px;top:12px;width:28px;height:28px;border:1px solid var(--line);background:var(--surface);border-radius:8px;font-size:16px;line-height:1}
.fld{display:block;margin:10px 0 4px;font-size:12px;font-weight:700;color:var(--muted)}
.drow{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.mrow{display:flex;justify-content:space-between;gap:8px;align-items:center;padding:5px 0;border-bottom:1px solid var(--line-soft)}
.mrow select{width:auto}
#drawer h4{margin:16px 0 4px;font-size:13px}
.hint{font-size:12px;color:var(--muted);margin:4px 0}
dialog{border:1px solid var(--line);border-radius:var(--radius);background:var(--surface);color:var(--fg);box-shadow:var(--shadow);padding:18px;max-width:580px;width:calc(100vw - 32px)}
dialog::backdrop{background:color-mix(in srgb,var(--fg) 45%,transparent)}
dialog h3{margin:0 0 6px}
dialog h4{margin:16px 0 4px}
dialog p{margin:4px 0 8px;color:var(--muted)}
#notice ul{margin:0;padding-left:18px}
@media(min-width:1100px){body.dr main{padding-right:436px}}
@media print{
 @page{size:A3 landscape;margin:10mm}
 header,.banner,#notice,.toolbar,#drawer,footer,.addc,.tiles,.legend-hide{display:none!important}
 body{background:var(--surface);-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .treewrap{overflow:visible}
 .card{border:0;padding:0}
}

.sv[data-act]{cursor:pointer}
.sv.nolead{border-color:var(--clash);color:var(--clash-fg);background:var(--clash-soft)}

.nest{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;align-items:start}
.nestdiv{border:1.5px solid var(--c);border-radius:var(--radius);background:color-mix(in srgb,var(--c) 8%,var(--surface));padding:10px}
.nestdiv h4{margin:0 0 8px;font-size:14px;display:flex;align-items:baseline;gap:8px}
.nestdiv h4 .nbtn{font-size:14px;flex:1}
.nestdiv h4 span{font-weight:500;font-size:12px;color:var(--muted)}
.stack{display:flex;flex-direction:column;gap:8px}
.teambox{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:7px 9px;font-size:13px;cursor:pointer}
.teambox:hover{background:var(--raised)}
.teambox.sel{outline:2px solid var(--focus);outline-offset:1px}
.teambox.dim,.nestdiv.dim{opacity:.35}
.teambox:hover .addc,.nestdiv h4:hover .addc{opacity:1}
.subteams{margin-top:8px;display:flex;flex-direction:column;gap:6px;padding-left:8px;border-left:2px solid var(--line)}
.none{font-size:11px;color:var(--faint);margin-top:6px}
.teambox.drop-in,.nestdiv.drop-in{box-shadow:0 0 0 2px var(--focus)}
.teambox.drop-before{box-shadow:0 -4px 0 0 var(--focus)}
.teambox.drop-after{box-shadow:0 4px 0 0 var(--focus)}
.teambox.dragging,.nestdiv.dragging{opacity:.5}
```

---

## 3. Page structure

Build this skeleton. Class names and ids matter, because the CSS and script use them.

```html
<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AWE structure and services map</title>
<style>/* the CSS from section 2 */</style>
</head>
<body>
<header>
  <div class="bar1">
    <h1><span class="logo" role="img" aria-label="VIVO">VIVO</span><span class="ttl" id="ttl" data-dyn>AWE structure and services map</span></h1>
    <div class="tabs" role="group" aria-label="View">
      <button data-view="structure" aria-pressed="true">Structure</button>
      <button data-view="services" aria-pressed="false">Service lines</button>
      <button data-view="sites" aria-pressed="false">Locations</button>
    </div>
    <span class="sp"></span>
    <button class="btn" data-act="add-top">Add area</button>
    <button class="btn" data-act="add-svc">Add service</button>
    <button class="btn" id="undo" data-act="undo" disabled>Undo</button>
    <button class="btn" data-act="print">Print</button>
    <button class="btn" id="theme">Light / dark</button>
    <button class="btn pri" data-act="dlg-open">Save and load</button>
  </div>
</header>
<div class="banner" id="exbanner">Showing example data. ... <button class="abtn" data-act="clear-example">Clear example data</button></div>
<div class="banner hidden" id="notice" data-dyn></div>
<main id="view" data-dyn></main>
<aside id="drawer" class="hidden" data-dyn aria-label="Details"></aside>
<dialog id="dlg"><div id="dlgbody" data-dyn></div></dialog>
<input type="file" id="file" class="hidden" accept=".json,.html,application/json,text/html">
<footer><span class="logo" role="img" aria-label="VIVO">VIVO</span><span>Built for Change</span></footer>
<script id="awe-data" type="application/json"> { ...the data, section 4... } </script>
<script> ...the tool's script, sections 5 to 10... </script>
</body>
</html>
```

Notes:
- Every element marked `data-dyn` is filled by the script. They are emptied when the tool saves a copy of itself (section 9).
- The example banner (`#exbanner`) shows only when `meta.example` is true. In the finished file `meta.example` is false, so it is hidden.
- All buttons that do something carry a `data-act` attribute and are handled by one click listener on `document` using `closest("[data-act]")`, so the innermost element with `data-act` wins. Form fields that change data carry `data-f` and are handled by one `change` listener.

---

## 4. Data model

All content lives in one JSON block: `<script id="awe-data" type="application/json">`. The script reads it with `JSON.parse(document.getElementById("awe-data").textContent)`. When writing JSON into the page, replace every `<` with `<`.

```json
{
  "meta": { "title": "AWE structure and services map", "customer": "AWE", "example": false, "updated": "YYYY-MM-DD" },
  "sites": ["Site name", "Remote"],
  "nodes": [
    { "id": "n1", "name": "Team name", "parent": null, "sites": ["Site name"], "notes": "", "source": "" }
  ],
  "services": [
    { "id": "s1", "name": "Service line name", "category": "Group", "scope": "in",
      "sites": ["Site name"], "lead": ["n1"], "support": ["n2"], "notes": "", "source": "" }
  ]
}
```

- `nodes` is a flat list. `parent` is the id of the team above, or `null` for a top-level area. Any depth is allowed. The order of the list is the display order among siblings.
- `scope` is `"in"` (in scope), `"un"` (unclear) or `"out"` (out of scope).
- `lead` lists the team ids that own the service. `support` lists the teams that contribute to it. A team cannot be in both lists for one service.
- `sites` on a node or service must be names that appear in the top-level `sites` list.

### Checking data on load (a function called `normalise`)

Run every dataset through these checks, both the embedded one and anything loaded later. Never throw. Fix what you can and collect plain-language notes to show the user:

1. Defaults: title "AWE structure and services map", customer "AWE", category "Other", scope "un" unless it reads as in or out ("in", "in scope", "yes" mean in; anything starting "out" means out).
2. Drop nodes and services with no name, and say how many.
3. Give every item a unique id if it is missing or duplicated (a short random id, prefix `n` for teams and `s` for services).
4. Add any site named on an item to the sites list if missing.
5. A node whose parent does not exist, is itself, or creates a loop is moved to the top level. Say how many.
6. Remove lead and support ids that do not match a team, and remove a team from `support` if it is also in `lead`. Say how many links were removed.
7. If the embedded JSON cannot be parsed at all, start blank and tell the user why.

Notes appear in the `#notice` banner (a list, with a "Dismiss" button).

---

## 5. Application state

Keep these in script variables:

- `D`: the current data (nodes, services, sites, meta).
- `ui`: `tab` ("structure", "services" or "sites"), `open` (what the side panel shows, or null), `showSvc` (false), `focus` (a flag to focus the name field of a newly created item).
- `undo`: a list of up to 60 JSON snapshots of `D`.
- Lookup maps `byId` (teams) and `svcById` (services), rebuilt at the start of every render.

Helpers:
- `kids(id)`: nodes whose parent is `id` (use `null` for top-level), in list order.
- `descIds(id)`: set of every descendant team id.
- `walk()`: all teams in tree order with their depth (used for indented lists).
- `svcFor(nodeId)`: services where the team leads or supports, each marked lead or support.

**`act(fn, redrawPanel = true)`**: push a snapshot of `D` onto the undo list (cap 60), run `fn` to change `D`, save to browser storage, then redraw. Every change to data goes through `act`, so every change can be undone. Field edits in the side panel pass `redrawPanel = false` so typing focus is not lost.

**Saving between visits**: store `D` in `localStorage` under the key `"vivo-awe-map:" + hash(rawEmbeddedJson)`, inside try/catch so the page still works if storage is blocked. Because the key depends on the embedded data, a new file with new data never picks up old stored data. On start, if stored data exists, use it and tell the user: "Your earlier changes were restored from this browser. To start again from the data this file came with, use Save and load, then Reset."

---

## 6. The three views

The three header tabs switch `ui.tab`. The selected tab has `aria-pressed="true"`. There are no summary tiles, filters or explanatory paragraphs on any view.

### 6.1 Structure (organisation chart)

A card containing a horizontally scrollable tree.

- At the top, centred, a purple box (`.nodebox.root`) showing `meta.customer` in bold with the small line "Top of the organisation (click to rename)". Clicking it opens the side panel to rename the organisation.
- Below it a vertical line (`.vline`), then a row (`.divrow`) with a horizontal line across the top. Each top-level team is a column (`.divcol`) with its own short vertical connector.
- Each column's first box is the top-level team, coloured with the department colour for that column: set `--c:var(--d{index % 11})` on the column, where index is the column number from 0. The top-level box has class `top`.
- Below it, its sub-teams are stacked vertically inside a `.kids` container (indented, with a thin vertical line on the left). Sub-teams can have their own `.kids`, to any depth. Every team box has a 4px left border in the column colour.
- Each team box (`.nodebox`, `draggable="true"`, `data-act="open-node"`, `data-id`, `data-drop="1"`) contains: a row with the team name as a bold button (`.nbtn`) and a small "+" button (`.addc`, `data-act="add-child"`, with a title and `aria-label` "Add a team under {name}"); then a small grey line (`.site`) listing its locations, or "No location set".
- Service chips are **not** shown on this view (`showSvc` is false). The code for chips exists in the team box but only runs when `showSvc` is true, which nothing turns on.
- If there are no teams: an empty-state message "There are no teams yet." with a primary button "Add the first top-level area", and the line "or use Save and load to load data."
- The selected team (the one open in the side panel) gets the class `sel`.

### 6.2 Service lines (teams with their services)

A card containing a responsive grid (`.nest`, `grid-template-columns:repeat(auto-fit,minmax(260px,1fr))`, `align-items:start`).

- Each top-level team is one column box (`.nestdiv`) with a 1.5px border in its department colour (`--c`) and a very light tint of that colour as the background. It is draggable and has `data-drop="1"` and `data-id`.
- Its heading row (`h4`) contains the team name as a button (`.nbtn`, opens the side panel), a muted count such as "5 teams" (the number of descendant teams), and a "+" button to add a sub-team.
- If the top-level team itself leads or supports services, show its chips under the heading.
- Then a vertical stack (`.stack`) of team boxes (`.teambox`), one for each direct sub-team. Each team box shows: the name button and "+" button, the locations line, then either its service chips or the text "No services mapped" (class `.none`). Sub-teams of that team appear nested inside it in a `.subteams` container, as further team boxes, to any depth.
- A team box is draggable, has `data-act="open-node"`, `data-id` and `data-drop="1"`.
- **Service chips** (`.sv`): one per service the team leads or supports. Class `sc-in`, `sc-un` or `sc-out` sets the border colour (`--d1` green for in scope, `--d4` olive for unclear, `--d6` grey for out of scope). A **solid** tinted chip (`.lead`) means the team leads; a **dashed** chip (`.sup`) means it supports. If the service has no lead team at all, add class `nolead`, which gives a red outline and light red fill. Each chip has `data-act="open-service"` and `data-id`, and a tooltip such as "Leads: In scope. Click to edit".
- Below the grid, if any service has neither a lead nor a supporting team, show a card titled "Service lines not on any team yet" with the text "Click one to edit it and choose which teams lead or support it." and a chip for each such service (red outlined, clickable).
- Below that, a small key: coloured squares for In scope, Unclear and Out of scope, then "Red outline: no lead team yet."

### 6.3 Locations

A card titled "Locations" with the sentence "The sites and places where teams are based and services are delivered. Renaming a location updates every team and service line that uses it." and a table with columns Location, Teams (count), Service lines (count), and a button column.

- Each row: a text input with the name (changing it renames the location everywhere; if the new name is empty or already used, show the notice "That location name is empty or already in use." and change nothing), the counts, and a "Remove" button (asks for confirmation, then removes the location from the list and from every team and service).
- A last row with a text input "New location name" and a primary button "Add location".

---

## 7. The side panel (`#drawer`)

A fixed panel on the right (see the CSS). It opens when the user clicks a team box, a service chip, or the root box. It has a "×" close button, and Escape closes it. While it is open on a wide screen (min-width 1100px) the body gets class `dr`, which adds right padding to `main` so the panel never covers the chart.

### 7.1 Edit team

Fields, top to bottom:
- **Name**: text input. Empty becomes "Unnamed team".
- **Locations**: one toggle chip (`.chip`, `aria-pressed`) per location in the list. If there are no locations, the hint "No locations yet. Add them on the Locations tab."
- **Sits under**: a select listing "(Top level)" and every team except itself and its own descendants, indented by depth (use an em space per level). Changing it moves the team to the end of the new parent's children.
- **Notes**: a text area.
- **Source (document and section)**: text input.
- Buttons: "Add team underneath", "Move up", "Move down" (swap with the previous or next sibling), "Delete". Delete asks for confirmation naming the team and how many sub-teams will also go, and also removes the team and its sub-teams from every service's lead and support lists.
- Heading "Service lines for this team", then one row per service: the service name with its scope pill, and a select with the options "Not involved", "Leads", "Supports". Changing it updates that service's lead and support lists (a team can only be in one of them).
- A final row: a text input "New service line this team leads" and an "Add" button, which creates a service with this team as lead (category "Other", scope "un").

### 7.2 Edit service line

Fields, top to bottom: **Name**; **Category** (text input with a datalist of existing categories); **Scope** (select: In scope, Unclear, Out of scope); **Where it is delivered** (one toggle chip per location); **Notes**; **Source (document and section)**; a "Delete service line" button (with confirmation); then heading "Teams" and one row per team in tree order, indented by depth, each with the same Not involved / Leads / Supports select.

### 7.3 Edit organisation

One text field, "Organisation name", which changes `meta.customer`.

Whenever a new team or service is created from a button, open its side panel and put the cursor in the Name field with the text selected. New teams are named "New team" and new services "New service line" (category "Other", scope "un").

---

## 8. Moving things: drag and drop

Team boxes (`.nodebox` in the chart, `.teambox` and `.nestdiv` in the service view) can be dragged. Use the native HTML drag events on `document`, with `closest("[draggable][data-id]")` for the source and `closest("[data-drop]")` for the target.

- Dragging a team onto another team's middle makes it the last child of that team ("in").
- Dragging onto the top 22% of a box inserts it before that team as a sibling ("before"). Dragging onto the bottom 22% inserts it after ("after"). A `.nestdiv` (a whole top-level box in the service view) always means "in".
- Dropping on the root box makes the team a top-level team, added at the end.
- A team cannot be dropped on itself or on any of its own descendants (do not allow the drop).
- While hovering, show a drop marker: class `drop-in` (a 2px focus-coloured ring), `drop-before` (a 4px bar above), `drop-after` (a 4px bar below). Clear all markers on drop and on drag end. The dragged box gets class `dragging` (half transparent).
- The move itself: remove the team from the list; for "in", set its parent to the target and append it to the end of the list; for "before" or "after", set its parent to the target's parent and insert it immediately before or after the target in the list.
- Every move goes through `act` so it can be undone.

---

## 9. Save and load

The "Save and load" header button opens the `<dialog>` with this content:

- Heading "Save and load".
- **Save your work**: "Save as an HTML file to reopen the tool with all your changes, or download just the data." Buttons: primary "Save as HTML file", and "Download data (JSON)".
- **Load data**: "Choose a saved HTML or JSON file, or paste JSON data below. This replaces what is on screen. You can undo it." Buttons: "Choose a file" (opens the hidden file input), a text area "Paste JSON data here" and a button "Load pasted data".
- **Start again**: "Reset to the data this file came with" (confirm, restore the embedded data and clear stored data) and "Clear everything" (confirm, blank map with no teams, services or locations).
- A "Close" button.

How saving works:
- **Save as HTML file**: set `meta.updated` to today (ISO date), save to storage, clone `document.documentElement`, empty every element with `data-dyn` and remove the `open` attribute from dialogs in the clone, set the clone's `#awe-data` text to the current data as formatted JSON (with `<` replaced by `<`), then download `"<!doctype html>\n" + clone.outerHTML` as `awe-structure-map-YYYY-MM-DD.html` using a Blob and a temporary link. The saved file opens with exactly the saved data.
- **Download data (JSON)**: the same data as `awe-structure-map-YYYY-MM-DD.json`.
- **Loading**: for a file or pasted text, if it contains `<script id="awe-data"` parse the page with `DOMParser` and read that script's text; otherwise parse it as JSON. If parsing fails, show the notice "That data could not be read (reason). Nothing has changed." and change nothing. Otherwise run `normalise`, replace the data through `act` (so it can be undone), close the dialog and show the notice "Loaded N teams and M service lines. You can undo this." plus any notes from `normalise`.

Other header and keyboard behaviour:
- **Undo**: disabled when there is nothing to undo. Restores the previous snapshot. Ctrl or Cmd + Z does the same when the cursor is not in a text field.
- **Print**: `window.print()`. The print stylesheet hides the header, banners, side panel and footer, sets A3 landscape, and keeps colours.
- **Light / dark**: toggles `data-theme` on `<html>` between "light" and "dark", starting from the system setting.
- **Clear example data** (banner): confirm, then blank map with `meta.example` false.
- **Header title** (`#ttl`): the title in bold, with a small line below: the organisation name, then " · updated " and the date in the form "15 Dec 2026" if `meta.updated` is set.
- Pressing Enter in a single-line text field leaves the field, which saves the change.
- Deleting or loading something that closes the open item also closes the side panel.

---

## 10. Quality requirements

- Every interactive thing is a real `<button>`, `<input>`, `<select>` or `<textarea>`. Toggle chips use `aria-pressed`. Icon-only buttons have `aria-label`. The focus outline in the CSS must stay visible.
- Escape all text from the data before inserting it into the page (`& < > " '`), including inside attributes.
- No console errors on load or when using any tab or button. The page must still work if `localStorage` is blocked.
- It must look right at about 1500px and about 900px wide. The header may wrap but nothing may overflow the page. The chart scrolls sideways inside its card.
- Check it in both light and dark themes.

---

## 11. Acceptance checklist for the tool

1. The file opens offline with no errors and shows the Structure tab.
2. The three tabs switch views. No tiles, filters or intro paragraphs appear.
3. Clicking a team opens the side panel and edits update the chart straight away.
4. A team can be dragged onto another team, onto the top or bottom edge of a team (reorder), and onto the root box. A team cannot be dropped inside itself.
5. "Add area", "Add service", the "+" buttons and the side panel buttons all work.
6. Undo reverses every change, including moves, deletes and loads.
7. Save as HTML gives a file that reopens with the same data. JSON can be downloaded and loaded back.
8. A service with no lead team shows a red-outlined chip.
9. Both themes look right.

---

## 12. Filling it with the bid data

Read every bid document in full: schedules, specifications, organisation charts and appendices. Work out what the documents tell us about the structure of the AWE organisation we would be working with, which services each part is responsible for, and where (which site or location) each team and service sits. Put the result in the JSON data block, replacing any example data.

Rules:

- **Use only what the documents say.** Do not add teams, services, sites or relationships from general knowledge of AWE or from the internet. If something looks missing, leave it out and report it in the summary.
- **No placeholder or example data.** `meta.example` must be `false` and `meta.updated` must be today's date.
- Use the documents' own names and spelling for teams, services and sites. British English and sentence case, except for proper names and acronyms.
- Keep the structure as the customer describes it, not as a supplier would organise itself. Use as many levels as the documents support.
- `lead` is the customer-side team that the documents identify as responsible for or accountable for the service. `support` is any team that contributes or receives it. If the documents do not say, leave `lead` empty. Do not guess. An empty lead is useful, because the tool highlights it.
- `scope`: `"in"` only when the documents clearly put the service in scope for this bid, `"out"` only when they clearly exclude it, and `"un"` when they are unclear, silent or contradictory.
- Capture every service line listed in the schedules, even if you cannot place it with a team yet.
- `sites`: every site or location named in the documents (for example a named site, "Remote" or "All sites"). Every site used on a team or service must also be in the top-level `sites` list, spelled identically.
- `source`: for every team and service, give the document and the section, schedule or page that supports it. If you inferred it, start the note with "Inferred:" and say why.
- `notes`: record anything the subject matter experts should check, such as conflicts between documents, missing information, or two names for the same team. If two documents disagree, use the more recent or more specific one and describe the conflict.

Check the data before replying: the JSON is valid (no trailing commas, no comments, straight quotes); every `parent`, `lead` and `support` value matches an existing team id; every site used is in the `sites` list; every service has a scope of in, un or out; no example data remains.

After the code, give a short summary in plain language with these headings: **What was found** (counts of top-level areas, teams, service lines and sites); **Gaps** (services with no lead team, teams with no location, anything unexplained); **Conflicts** (where documents disagree); **Assumptions** (anything inferred, and why); **Questions for the subject matter experts** (the ten things to confirm first).
