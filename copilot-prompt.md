# Copilot prompt: build the AWE structure and services map

How to use this: in Copilot, attach `awe-structure-map.html` and every bid document (schedules, specifications, organisation charts, appendices). Paste everything below the line into the chat.

---

You are helping a bid team prepare for a contract with the Atomic Weapons Establishment (AWE). I have attached:

1. `awe-structure-map.html`, a finished, working, single-file tool for mapping an organisation's structure and its service lines.
2. The bid documents, which describe AWE and the services we would deliver.

## What I need

Read every bid document in full. Work out what the documents tell us about the structure of the AWE organisation we would be working with: its divisions, departments and teams, which services each part is responsible for, and where (which site or location) each team and service sits. Then put that into the tool so my team can review it and change it in a workshop with subject matter experts.

Give me back one finished file: a copy of `awe-structure-map.html` with the data replaced.

## The only thing you may change

The HTML file contains one data block:

```html
<script id="awe-data" type="application/json"> ... </script>
```

Replace the JSON inside that block. Do not change any other part of the file: not the CSS, not the JavaScript, not the layout, not the colours, not the wording. The tool already supports editing, drag and drop, filters, saving and printing.

## Data format

The JSON has four parts. Keep exactly these field names.

```json
{
  "meta": {
    "title": "AWE structure and services map",
    "customer": "AWE",
    "example": false,
    "updated": "YYYY-MM-DD"
  },
  "sites": ["Site name", "Another site", "Remote"],
  "nodes": [
    {
      "id": "n1",
      "name": "Name of the division, department or team",
      "parent": null,
      "sites": ["Site name"],
      "notes": "Anything useful, including gaps or doubts",
      "source": "Document name, section or page"
    }
  ],
  "services": [
    {
      "id": "s1",
      "name": "Name of the service line",
      "category": "Group the service belongs to",
      "scope": "in",
      "sites": ["Site name"],
      "lead": ["n1"],
      "support": ["n2", "n3"],
      "notes": "",
      "source": "Document name, section or page"
    }
  ]
}
```

Rules for each field:

- `meta.example` must be `false`. `meta.updated` is today's date as `YYYY-MM-DD`.
- `sites`: every site or location named in the documents, such as a named site, "Remote" or "All sites". Every site used on a team or service must also appear in this list, spelled identically.
- `nodes` is a flat list. `parent` is the `id` of the team above it, or `null` for a top-level area. Use as many levels as the documents support. Every `id` must be unique, and every `parent` must match an `id` that exists.
- `services`: `scope` must be exactly `"in"`, `"un"` or `"out"`. Use `"in"` when the documents clearly put it in scope for this bid, `"out"` when they clearly exclude it, and `"un"` when the documents are unclear, silent or contradict each other.
- `lead` is the list of team ids that own or are accountable for the service. `support` is the list of team ids that contribute or consume it. A team must not be in both lists for the same service. Use the customer-side team that the documents identify as responsible for or receiving the service. If the documents do not identify one, leave `lead` empty. Do not guess.
- `source`: for every item, say which document and which section, schedule or page supports it. If an item is inferred rather than stated, begin the note with "Inferred:" and explain why.
- `notes`: record anything the subject matter experts should check, such as conflicting documents, missing information, or two names for the same team.

## Rules

- **Use only what the documents say.** Do not add teams, services, sites or relationships from your general knowledge of AWE or from the internet. If something looks missing, leave it out and record it in your summary instead.
- **Do not invent.** There must be no placeholder or example data left in the file. Remove all of the example teams, services and sites that came with the tool.
- **Use the documents' own names**, with their own spelling, for teams, services and sites. Write in British English, in sentence case, apart from proper names and acronyms.
- If two documents disagree, use the one that is more recent or more specific, and describe the conflict in `notes`.
- Capture every service line listed in the schedules, even if you cannot yet place it with a team. A service with an empty `lead` is useful: the tool highlights it so we can resolve it in the workshop.
- Keep the structure as the customer describes it, not as you think a supplier should organise itself.

## Check your work before you reply

1. The JSON is valid: no trailing commas, no comments, straight quotes only.
2. Every `parent`, `lead` and `support` value matches an existing node `id`.
3. Every site named on a node or service is in the top-level `sites` list.
4. Every service has a `scope` of `in`, `un` or `out`.
5. Nothing else in the HTML file has changed.
6. No example data remains and `meta.example` is `false`.

## What to send back

1. The finished file, named `awe-structure-map-extracted.html`, as a downloadable file. If you cannot produce a downloadable file, paste only the contents of the JSON data block in a single code block instead. I can load it into the tool with the "Save and load" button.
2. A short summary, in plain language, with these headings:
   - **What was found:** the number of top-level areas, teams, service lines and sites.
   - **Gaps:** service lines with no lead team, teams with no location, and anything the documents do not explain.
   - **Conflicts:** places where documents disagree.
   - **Assumptions:** anything you inferred, and why.
   - **Questions for the subject matter experts:** the top ten things they should confirm first.
