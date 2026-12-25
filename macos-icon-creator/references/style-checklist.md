# Visual validation

## Inspect actual output

For a complete project inspect all seven square sizes in pixels. View at intended size first, then magnify. For a focused correction reproduce the failing case and check adjacent sizes and unaffected regions. Repeat affected checks after every change.

| Pixels | What to inspect |
| --- | --- |
| 16 | Dominant silhouette and value structure, disappearing gaps, contact with the canvas edge |
| 32 | Recognition, supporting cues, negative space and distinctness from neighbors |
| 64 and 128 | Depth, material separation, gaze and expression, merged dark areas |
| 256 and 512 | Curvature, bevel widths, texture, stippling and accumulated opacity |
| 1024 and source scale | Missing layers, clipping seams, gradient banding, tangent breaks and reflected light |

- Check dimensions, nonempty alpha, faint and half-alpha bounds, clipping and unexpected edge contact. When an SVG is present, parse it for a valid viewBox, duplicate IDs, unresolved local href and paint references, external dependencies and unintended bitmap content. Compare expected groups with visible layers. A valid reference can still render incorrectly.
- Check proximity, alignment, repetition and contrast (PARC). Follow each contour into the frame or behind its neighbor. Look for arbitrary cutoffs, near-tangencies and exposed edges. Check both corners and multi-surface crossings. Verify that light and shadows explain contact and elevation.
- Compare on light and dark backgrounds and in grayscale.

## Family sheets

1. Fix the order across every row and revision. Use equal canvases with native footprints and record half-alpha dimensions, solid area as a fraction of the canvas, margins and peak edge alpha at master and delivery sizes in a separate key. Respect exclusions on historical art.
2. Show color on light and dark backgrounds, unlabeled grayscale and unlabeled silhouettes. Include actual-size 16 and 32 px rows and simulated Dock views with neighbors. Check recognition, shared lighting, alignment and relative weight before considering [optical normalization](output-shape.md#optical-normalization).
3. Regroup extremes beside category neighbors in a second strip. Equal tiny bounds can hide differences in weight. Check the housing separately from the central mark on charcoal and white. Distinguish a lost decorative fitting from a merged support or missing expression. An opaque reference matte cannot measure the silhouette.
4. Pair the sheet with matched crops from each 1024 px render path. For each icon use identical coordinates and magnification across paths. Include the darkest contact, the narrowest glint and any junction where the two meet. Check for vanishing highlights or a second shadow band before changing geometry.

## Compare approved references and revisions

1. Place the reference on the left and result on the right at matched canvas dimensions, alignment and color space. Compare before and after with the same renderer and sampling path. Include the actual destination output separately.
2. Magnify identical crop coordinates at the same scale. Include silhouette turns, highlights, dark contacts and identity features. For a local edit compare protected regions outside the change as well.
3. Composite each image over black and again over white. For each background compute absolute RGB differences. Take the larger difference per channel at each pixel across both backgrounds. Amplify for visibility, for example 5× clamped to 255. This exposes alpha effects while ignoring invisible RGB.
4. Investigate thin paired edges for registration or contour shifts, broad bands for shading and isolated voids for missing layers. Check antialiasing, interpolation and sampling before changing geometry. Compare [render paths](output-shape.md) on the same detail.
5. Judge the whole image again. Transparent margins dilute mean errors. Small differences can change a gaze, and convincing texture can raise error. Use measurements to locate discrepancies. Visual inspection decides artistic quality without a universal numerical cutoff.

Record the source version, renderer, direct or master dimensions, reduction method, sizes actually viewed, packaging path and findings. Separate generated files from inspected results. Identify untested engines, appearances, compilation and installed-app checks explicitly when relevant.

## Independent review

For artistic sign-off, give a reviewer the exact revision, registered reference pairs, matching detail crops, differences and actual-size proofs. Ask which identity cues, contacts or contours changed. Separate visible blockers from optional polish and record accepted tradeoffs.

Review individual fidelity first, then the full collection in native framing. Keep an untouched baseline. If sizing tests are requested, show before and after in fixed order and verify unaffected neighbors pixel for pixel. Record the specific decision for each transform. Distinguish the reviewer’s recommendation from the owner’s approval and from permission to integrate.
