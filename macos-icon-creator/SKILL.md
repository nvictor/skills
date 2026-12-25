---
name: macos-icon-creator
description: Create, redesign, reconstruct from a raster reference, refine, review or export macOS app icons and icon families. Use for sculpted editable SVGs, Dock comparisons, asset catalogs, ICNS and layered Icon Composer artwork.
---

# macOS Icon Creator

## Decide what governs the work

Before opening artwork, infer the task from the request. Use [operating modes](references/operating-modes.md) to record the authoritative source, fixed choices, permitted changes, deliverables, approval points and validation criteria in working notes. Ask only about unresolved choices that affect the result.

- **Create** a new identity from the product and brief.
- **Redesign** an existing identity. For a fresh direction, defer old art and any previews that reveal it.
- **Reconstruct** a specific image faithfully. Start with [reference analysis and staged construction](references/reference-reconstruction.md).
- **Refine** only the stated defect in approved work.

For review or export alone, freeze the approved source and go straight to the relevant checks below. Keep proposals, approved art and generated proofs separate. Respect existing approvals. Design review, export and replacement of shipping assets are separate decisions.

## Build and verify

1. Apply [design principles and subject integration](references/macos-icon-principles.md) within the allowed scope. For sculpted work, establish volume and contact before adding finish. Follow the approved style.
2. Use [editable SVG construction](references/svg-construction.md). Consult only relevant sections on [physical surfaces](references/sculpted-materials.md#physical-surfaces), [organic and translucent forms](references/sculpted-materials.md#organic-and-translucent-forms) or [characters and fabric](references/sculpted-materials.md#characters-and-fabric). Use [nvictor/icons](https://github.com/nvictor/icons) as an optional external study collection once the direction is fixed. Keep its artwork and project measurements there.
3. Pair each new concept with a concise [JSON brief](schema/icon-brief.schema.json) matching the finished SVG. Keep history and review notes with the project.
4. Compare [rendering and export paths](references/output-shape.md) and inspect [actual-size proofs and differences](references/style-checklist.md). Repeat affected checks after each correction.
5. For a family, complete [independent review and sizing](references/style-checklist.md#independent-review) before freezing exports. When the artwork and delivery path are already approved, proceed directly to [package verification](references/output-shape.md#package-for-the-destination).
6. Link the requested files and show a preview where possible. Summarize the decision, visible deviations, renderer, sizes and export paths inspected and anything unverified. Include fenced source only on request or when files cannot be delivered.
