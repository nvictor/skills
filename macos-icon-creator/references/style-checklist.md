# Raster Review

## Render the deliverable

Render the final SVG and inspect the actual raster output at 16, 32, 64, and 128 px, plus a larger view for join and material defects. View small samples at their intended display size; zooming alone conceals readability problems. Check transparency and edge contrast against light and dark backgrounds.

Use a renderer available in the environment and record which one was used. A browser preview can support design review, but it does not establish fidelity in a different export pipeline. When a destination or export tool is known, inspect its output too. If that path is unavailable, identify it as unverified.

AppKit’s `NSImage` SVG rendering can omit filter shadows. Treat this as a demonstrated compatibility risk, not a claim that all Apple renderers behave alike. Check filters, clipping, masks, gradients, transparency, and bounds in the actual destination. If effects disappear, use supported vector shading or a verified raster export when appropriate to the requested deliverable.

Quick Look can provide a convenient macOS preview, for example:

```bash
qlmanage -t -s 512 -o /tmp /absolute/path/icon.svg
```

Its thumbnail is not proof of another renderer's output. Inspect the generated image's canvas and background before using it for small-size comparisons. Distinguish a downsampled large render from output rendered directly at a target size when evaluating an export pipeline.

## Inspect and revise

- At 16 px: does the dominant silhouette and value structure survive?
- At 32 px: is the primary object recognizable, with essential supporting cues distinct?
- At 64 and 128 px: does depth read clearly without muddiness or distracting detail?
- At larger sizes: are joins smooth, overlaps intentional, and effects free of clipping or unwanted seams?

Use PARC to check proximity of related features, alignment of joins, repetition of lighting cues and contrast between primary and supporting forms.

## Subject and container

Inspect the full silhouette at actual size and magnify the joins.

- Does the foreground belong to its surrounding composition?
- Are any shapes terminating at arbitrary horizontal or vertical edges?
- Are visible gaps intentional?
- Should the subject continue into the icon boundary?
- Does the background contribute meaningfully to the design?
- Do shadows describe a believable physical relationship?
- Does the icon read as one cohesive object or scene?
- Are there clipping seams, unintended tangencies or exposed edges?

After a correction, rerender the affected output. Report only meaningful findings and any unresolved limitation; do not claim readability from SVG source inspection alone.

## Compare a family

Render 16, 32, 64, 128, 256, 512 and 1024 px. Keep comparison columns in the same order across revisions. Use unlabeled grayscale strips, both light and dark surrounds and a simulated Dock. Check whether neighboring silhouettes merge or one tile dominates. Revisit the smallest failing size after each change.

Check dimensions, alpha bounds, missing layers and duplicate IDs programmatically. These checks cannot judge expression or optical balance. A horizontal or vertical stroke can have a zero-area bounding box. Use solid paint or explicit user-space gradients if it disappears. Inspect the largest render for seams where paths overlap.

## Approved references

Verify source bytes against the supplied originals. Compare same-size raster pairs on both light and dark backgrounds. Alpha bounds reveal shifts and cropping. Pixel differences can reflect antialiasing or gradient interpolation. Investigate the location before editing geometry. For a tiny join defect, show a magnified crop alongside an actual-size sample, using the same renderer for both versions. Keep unapproved alternatives out of exports.
