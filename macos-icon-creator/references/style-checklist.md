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

1. Fix the order across every row and revision. Use equal canvases with native footprints and record half-alpha dimensions and margins in a separate key. Respect exclusions on historical art.
2. Show color on light and dark backgrounds, unlabeled grayscale and unlabeled silhouettes. Include actual-size 16 and 32 px rows and simulated Dock views with neighbors. Check recognition, shared lighting, alignment and relative weight before considering [optical normalization](output-shape.md#optical-normalization).
3. Pair the sheet with matched crops from each 1024 px render path. For each icon use identical coordinates and magnification across paths. Include the darkest contact, the narrowest glint and any junction where the two meet. Check for vanishing highlights or a second shadow band before changing geometry.

## Compare approved references and revisions

1. Place the reference on the left and result on the right at matched canvas dimensions, alignment and color space. Compare before and after with the same renderer and sampling path. Include the actual destination output separately.
2. Magnify identical crop coordinates at the same scale. Include silhouette turns, highlights, dark contacts and identity features. For a local edit compare protected regions outside the change as well.
3. Composite each image over black and again over white. For each background compute absolute RGB differences. Take the larger difference per channel at each pixel across both backgrounds. Amplify for visibility, for example 5× clamped to 255. This exposes alpha effects while ignoring invisible RGB.
4. Investigate thin paired edges for registration or contour shifts, broad bands for shading and isolated voids for missing layers. Check antialiasing, interpolation and sampling before changing geometry. Compare [render paths](output-shape.md) on the same detail.
5. Judge the whole image again. Transparent margins dilute mean errors. Small differences can change a gaze, and convincing texture can raise error. Use measurements to locate discrepancies. Visual inspection decides artistic quality without a universal numerical cutoff.

Record the source version, renderer, direct or master dimensions, reduction method, sizes actually viewed, packaging path and findings. Separate generated files from inspected results. Identify untested engines, appearances, compilation and installed-app checks explicitly when relevant.

## Optional project tooling

When working in `~/Developer/icons`, consult its README and the relevant study instructions. Keep generated proofs in isolated build directories. The checks above also work with a standalone SVG renderer and an image comparison tool.

- `scripts/collection.py` and `scripts/review.py` check the approved inventory, source integrity, AppKit renders and optional archive proofs. Their baseline count, viewBox and bounds are collection-specific.
- `scripts/render.swift` draws direct sizes. The Sculpted study helpers adapt a copy for source-sized comparisons, crops and difference maps. Kakashi adds both reductions. These helpers assume specific filenames, dimensions, crops and existing gallery proofs.
- `scripts/gallery.py` assembles contact sheets and writes Gallery.png at the repository root. Isolate that output and avoid historical sheets when prior art is excluded. Integration checks protected areas. Trees tests mixed sampling and packaging. Use project-specific regions only for their intended art.
- `scripts/stage.py` distinguishes approved proofs from AppKit tests, stages catalogs and round-trips ICNS. `scripts/compile.sh` tests a particular asset compiler configuration. Verify target settings separately.
