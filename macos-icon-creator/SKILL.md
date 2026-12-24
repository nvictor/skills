---
name: macos-icon-creator
description: Design, refine, compare, and export macOS app icons as editable SVGs, layered Icon Composer artwork, or macOS asset catalogs. Use for individual apps and icon families.
---

# macOS Icon Creator

1. **Establish the baseline.** For approved artwork, preserve the source, metaphor, silhouette, proportions, palette and expression. Limit work to verified defects. Keep proposals separate and show matched before/after renders before adopting a visible change.
2. **Understand the product.** Read the brief, README and screenshots. Identify what people do repeatedly, what they recognize, and which choices are intentional. Inspect the active target, original art, and compiled icon separately. A catalog and a layered icon may share a name and show different artwork.
3. **Define how the subject belongs to the container.** Use the [composition approaches](references/macos-icon-principles.md#subject-and-container) to decide where forms meet, overlap or separate. For new designs or authorized redesigns, compare distinct silhouettes at 32 px. For refinements, compare the affected joins with the approved original.
4. **Check the neighborhood.** Compare with likely lookalikes in grayscale. Share lighting or construction across a family while varying the largest internal shape. For examples see `~/Developer/icons` or [nvictor/icons](https://github.com/nvictor/icons). Neither is required.
5. **Build for the destination.** Pair a self-contained editable SVG with a [brief](schema/icon-brief.schema.json) for new concepts. Follow [export guidance](references/output-shape.md) for standalone and layered artwork. Use named groups and an explicit viewBox. Keep essential geometry independent of fonts and external assets.
6. **Render and inspect.** Follow the [raster checklist](references/style-checklist.md). Compare the actual export with the concept. Distinguish source defects from renderer differences. Repeat the comparison after each correction. State exactly which renders were inspected and what remains unverified.

Keep historical art and decisions with the project. Treat design review, export, and changing shipping assets as separate steps. Respect approval checkpoints.
