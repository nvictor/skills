# Reference reconstruction

## Register the proof

Preserve the original file separately and compare its bytes or checksum with the supplied original. Record native width and height, origin, axis directions, alpha or matte and any padding. Start in source pixels with the same viewBox. If delivery calls for a different footprint, record the scale and translation and apply that mapping consistently to comparison copies. Never independently auto-fit each image. Check the original registration as well.

Make a short measurement sheet before drawing.

- Record nonzero and half-alpha bounds separately. Inspect faint pixels for connectivity. Preserve isolated low-alpha noise in the reference without fitting the outline to it. Trace continuous halos back to the body and check whether they fade naturally or stop abruptly at the canvas. Record optical center, margins, occupied proportions and the negative spaces that must survive. For opaque proofs identify the visible face independently of the matte.
- Take horizontal spans at several heights and vertical spans through critical turns. Record both boundaries, extrema, flattening points, tips, notches and tangent reversals. Preserve unequal radii and offsets.
- Sketch the overlap order from back to front. Mark each crossing, which outline continues, what is hidden and which surface receives the shadow. Label inferred geometry explicitly.
- Sample small neighborhoods along and across ridges and through shadows. Record coordinates, representative colors, transition widths, highlight centers and where the tone recovers. Separate the broad light direction from local reflections and contact darkening.
- Rank the landmarks whose movement would change identity. Include openings, gaze and feature gaps even if they occupy very few pixels.

## Build in passes

Render and inspect each pass beside the registered proof at source scale and a small size. Use the same crops through revisions. Resolve the earliest failing pass before adding detail.

1. **Silhouette and proportions.** Block in flat masses. Compare the measured spans, margins and weight.
2. **Major forms.** Separate components in depth order. Extend covered forms behind their occluders. Toggle each occluder to inspect hidden overlaps. Restore it and check every side of the junction for exposed corners, hairlines and lost gaps. Sample across the center and along every arm. Confine side reflections to their planes before placing the narrow ridge glint.
3. **Identity.** Match signature turns, feature endpoints and facial landmarks in context. Revisit the contour if a gap reads incorrectly.
4. **Volumes.** Give each material a base color and broad tonal roll. Check sections through the thickest and thinnest areas.
5. **Lighting and shadows.** Place the key light, bevels, recesses, short contacts and broad cast shadows. Check falloff on each receiving surface using the [shadow comparison](svg-construction.md#light-in-coordinates).
6. **Reflections and detail.** Fit local highlights and reflected color to the measured widths. Inspect smooth shading before trying removable texture.
7. **Optical refinement.** Compare registered crops, difference maps and final-size proofs using [visual validation](style-checklist.md). Recheck identity after shading. Report remaining deviations, including any introduced by export.
