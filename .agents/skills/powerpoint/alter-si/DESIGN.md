# Alter-si presentation design system

## Scope and source

Default for **new** PowerPoint presentations unless the user explicitly requests another design or template. Preserve the design of an existing presentation unless a redesign is requested. This is a practical reconstruction of the supplied example, not a verified corporate brand manual or a guarantee of pixel-perfect output.

- Canonical working template: [assets/alter-si-template.pptx](assets/alter-si-template.pptx), a copy of `Work_data/Thème.pptx` supplied by the user. It includes seven example slides, masters, layouts and embedded visual assets. Preserve it unchanged; write output elsewhere.
- The extracted PNGs in [assets/](assets/) and [icon assets/](assets/icon%20assets/) are copies of the template's embedded media. Use the actual template first, retaining its embedded assets on every reused slide. Use logo and organic-shape assets when appropriate to the source composition. The icons in `assets/icon assets/` are secondary: use them sparingly, only when relevant to the content or source layout, not as a default decoration. For additions that require a logo, organic shape or illustration, use the corresponding supplied PNGs rather than redrawing them, using generic icons or generating substitutes. Preserve transparency, aspect ratio and the template's scale and placement. Do not force unrelated decorations onto every slide. If a required original asset cannot be used, report the blocker rather than silently substitute it.
- The source may evolve independently: this bundled copy is a snapshot. If asked to refresh it, compare against the source before replacing it and revalidate the asset inventory and design facts.

## Required workflow

1. **Start from the real slides, not an approximation.** Open a copy of `assets/alter-si-template.pptx`; inspect its seven slides and select the closest example for each intended slide. Duplicate the actual example slide with all its shapes, groups, relationships, inherited layouts, fonts and assets intact, then replace the text in existing objects. If a verified template layout reproduces the example faithfully, it can be used instead. A blank slide plus logo/colors, `apply_professional_design`, or a generic preset does not reproduce this design. Never assume `add_slide` with a standard layout index selects a template layout.
2. **Check tooling before committing.** Inspect available operations and verify duplication, editing and removal on a disposable copy. The CLI's documented operations do not establish that deleting or duplicating an existing slide is supported. Use another verified PowerPoint-capable editor if necessary; don't fabricate a tool operation. If the tools cannot preserve the original slide structure, stop and report the blocker rather than produce a visually unrelated deck or leave unused example slides.
3. Preserve the 16:9 canvas (10 × 5.625 inches), the source's visual identity, backgrounds, master artwork, line weights and grouping. Keep original example geometry when reusing a composition; when adapting it for a different message, deliberately rearrange editable content while preserving the brand's scale, hierarchy and clear space. Retain the source's embedded visual assets and use the supplied extracted assets whenever adding corresponding visuals; do not replace them with generic or generated substitutes. Preserve text run formatting where applicable; avoid moving grouped shapes based on their local XML coordinates. Adapt content length to the available boxes. Don't overwrite the source template.
4. Before finalizing, check that Changa One, Poppins and Poppins SemiBold actually resolve in the rendering environment; the example slides explicitly request them, while embedded theme defaults alone do not describe their appearance. If missing, obtain installation or substitution authorization; do not silently substitute and claim an exact match. Font presence in the PPTX or in a different application is not proof the renderer can use it.
5. Remove all irrelevant examples and replace sample labels, dates, section numbers and palette codes where inappropriate. Save to the requested output path; reopen and inspect slide count, text and masters. Render the result and the corresponding source slides in the same environment and visually compare every slide at the same aspect ratio. Check title hierarchy, shapes, margins, number alignment, line and image positioning, text wrapping and contrast. Fix and re-render until faithful. If a font, renderer, cloning operation or comparison is unavailable, explicitly report what could not be verified; never claim an exact reproduction.

## Design tokens and typography

The example slide showing the palette explicitly labels these five colors:

| Role candidate | Hex |
|---|---|
| Warm off-white | `FEF9F3` |
| Pale gold | `FFDB9C` |
| Coral | `FFAB9A` |
| Burgundy | `773344` |
| Deep teal | `115B6C` |

Additional colors in the embedded theme include gold `F5CA7E`, mint `9EC5C0`, dark gray `595959`, black and white. Prefer the five displayed colors for additions; derive actual combinations and contrast from the chosen template slide. Do not assume every background, title or accent uses a single fixed token.

The embedded theme defines Arial for major/minor Latin fonts, but explicit formatting on example slides uses **Changa One** for prominent display/section titles and **Poppins** / **Poppins SemiBold** for supporting text and labels. These explicit slide fonts take precedence where applicable; preserve inherited formatting from the template. Check availability and visual rendering: do not silently claim fidelity if fonts are substituted. Do not distribute fonts or assume a fallback matches their metrics.

## Visual vocabulary and assets

The template combines warm light surfaces, high-contrast dark teal/burgundy text or accents, large organic color blobs, bold rounded display lettering, prominent numbered sections, and soft white dimensional illustrations. Use generous negative space and keep decorative graphics subordinate to the content. The actual examples and masters govern placement and sizing; these are observations, not universal rules.

| Extracted asset | Content and use |
|---|---|
| `assets/image1.png` | Overlapping teal and pale gold organic shapes. Essential background corner anchor. |
| `assets/image2.png`, `assets/image6.png` | Burgundy organic shapes. Ideal for security/warning accents in slide corners. |
| `assets/image3.png` | Deep teal organic shape. |
| `assets/image4.png` | Black ALTER SI wordmark; place top-right on every content slide at `(8.15, 0.38, 1.40, 0.26)`. |
| `assets/image7.png` | Pale gold organic shape. Excellent warm backdrop for content stacks and hero slides. |
| `assets/image9.png`, `assets/image11.png` | Coral organic shapes. |
| `assets/image10.png` | Mint organic shape. |
| `assets/icon assets/image12.png` | White 3D Clipboard / Checklist: framing, audits, specifications, methodology. |
| `assets/icon assets/image14.png` | White 3D Growth chart: performance, business impact, ROI. |
| `assets/icon assets/image15.png` | White 3D Light bulb: ideas, business use cases, innovation. |
| `assets/icon assets/image18.png` | White 3D Handshake: partnership, Alter-SI engagement, trusted integration. |
| `assets/icon assets/image19.png` | White 3D Robot: AI agent, automation, intelligent assistant. |
| `assets/icon assets/image20.png` | White 3D Rocket: deployment, fast results, execution, scaling. |
| `assets/icon assets/image5.png`, `image8.png`, `image13.png`, `image16.png`, `image17.png`, `image21.png` | Additional 3D illustrations: speech bubble, paper plane, plant, books, mug, glowing bulb. |

## Reference slide compositions

The following describes the user's supplied source and screenshot, not a generic corporate presentation. Reuse exact source objects; dimensions are approximate and not a replacement for the template.

- **Slide 1 — cover:** white/light background, thin black horizontal rule near the top stopping before the black ALTER SI wordmark at upper right; title at left around `(1.07, 1.46)` inches, highlighted subtitle below around `(1.13, 2.74)` and a smaller date beneath. Overlapping pale-gold and dark-teal organic shapes occupy the lower-right corner and are cropped by the slide edge. Preserve the existing shapes and highlight; don't replace them with a full-color background or a centered title.
- **Slide 2 — agenda:** thin black horizontal rule spans nearly the full width near the top; large bold black `Planning` heading at upper left. Four rows near the middle each pair a bold two-digit black number over a small pale-gold highlight with a text label to its right. The number/label rows are grouped: reuse or duplicate the group, not isolated XML offsets, and adjust content to fit.
- **Slide 3 — title/body:** numbered section header and subtitle form the common content-slide frame. Inspect this actual slide when a title/body slide is needed.
- **Slide 4 — three-column blocks:** large two-digit black section number at top left, a subtitle beneath with a short teal vertical rule at its left, and three evenly spaced pale off-white rounded cards. Each card has a small pale dimensional illustration overlapping its upper edge and a centered bold label. Keep cards, whitespace, icons and their alignments; don't substitute filled teal cards or arbitrary geometric icons.
- **Slide 5 — palette example:** same numbered header and subtitle frame, followed by five evenly spaced rounded swatches. This is a palette example, not a mandatory business slide; do not accidentally deliver color codes as presentation content.
- **Slide 6 — timeline:** same numbered header and subtitle frame; a fine dark horizontal line with six evenly spaced burgundy dots. Adapt the number of milestones only while preserving the line-and-dot style and spacing.
- **Slide 7 — illustrations:** same numbered header and subtitle frame and a grid of light monochrome dimensional illustrations. This is an icon library example, not a mandatory content slide.

The supplied screenshot is a visual reference for composition, not proof of font fidelity in every environment. In particular, visible text rendering can differ when fonts are substituted. Reproduce the actual source geometry and inspect rendering on the target system.

## Design philosophy & optional composition patterns

Treat this file as an **art direction**, not a mandatory block template. Let the message dictate the layout — never force specific blocks, cards, arrows, or decorations onto every slide.

### Core Principles
- **Content-first hierarchy**: Choose the lightest structure that makes the slide's single core idea instantly scannable.
- **Anti-monotony**: Avoid repeating the exact same layout across consecutive slides; vary rhythm naturally (e.g., editorial text, visual split, data/table, timeline, key metric, structured blocks) to match each slide's purpose.
- **Generous whitespace**: Keep slides open and breathable. Negative space is part of the brand look.
- **Subordinate brand accents**: Keep decorative graphics secondary to the message.

### Optional Asset Usage
- **Organic background shapes** (`image1.png`, `image2.png`, `image7.png`, `image9.png`, etc.): Available to warm up a canvas or anchor a corner slightly cropped by the slide edge. Optional — leave a slide clean if it already feels balanced.
- **3D white illustrations** (`assets/icon assets/`): Signature accents to use sparingly when the metaphor directly fits the content (e.g. `image19.png` AI/robot, `image12.png` framing/audit, `image20.png` launch/results, `image18.png` partnership, `image15.png` ideas/use cases). Do not force them as default decoration.

### Optional Pattern Repertoire
Use these as inspiration when they fit the message — never as a fixed checklist or rigid coordinate grid:
- **3-Column Triptych** (echoes Slide 4): Useful for 3 parallel pillars, offerings, or steps; optionally accented with matching 3D illustrations.
- **Asymmetric Hero + Stack**: One focal statement paired with concise supporting points (good for deep dives or architecture).
- **Contrast Split-Screen**: Two side-by-side panels highlighting opposites (e.g., Before/After, Problem/Solution) using subtle Burgundy vs. Deep Teal accents.
- **Linear Flow / Cascade**: Sequential stages linked with directional arrows — use **only** when illustrating a genuine process, causal chain, or escalation.
- **Quadrants / Grid**: Compact grouped dimensions (e.g., governance layers, 2×2 comparisons).
- **Editorial / Data / Timeline**: Freeform headline + concise body, big KPI callouts, clean tables/charts styled in the palette, or horizontal timelines (echoes Slide 6).

### Scannability & Component Guidelines
- Avoid dense prose walls; favor clear titles, short keywords, and tight supporting points (adapt typography and structure to the content rather than forcing a single card formula on every slide).
- **Bottom banners & arrows are optional, never default**: Do **not** systematically add a bottom callout banner or `Step A ➔ Step B ➔ Outcome` arrow bar. Only include a synthesis footer or arrow sequence when the slide explicitly calls for a takeaway summary or a linear flow.

## Composition guide

- **Cover:** start from the template title slide; replace title, subtitle and date and preserve its inherited brand graphics.
- **Agenda:** inspect the 3-, 4- or 5-point agenda layouts; keep the numbered structure and concise headings. The example agenda uses Poppins and Changa One with pale-gold accents.
- **Sections:** the examples use large display headings, supporting subtitle and two-digit section numbering. Reuse the actual section layout/objects and adapt text rather than reconstructing by guesswork.
- **Content and blocks:** use a suitable title/body or block layout; structure information into a few readable units. For a visual accent, reuse an organic shape or, sparingly when relevant, a white illustration from `assets/icon assets/`, respecting its aspect and transparent background.
- **Charts/tables:** use editable objects when supported; style them with the palette and legible labels. Check contrast and avoid encoding meaning with color alone. Avoid inventing values or assuming an example palette slide is data.

## Boundaries

Do not overwrite the bundled or original template. If the template or assets are unavailable, or required edits cannot be made safely, explain the limitation and ask before using an alternative design. The template and extracted assets are provided for this workspace task; no broader licensing or redistribution rights are asserted.
