# Editable SVG construction

## Contours and paint

- Use an explicit viewBox and self-contained geometry. Keep essential shapes independent of fonts and external assets. For editable reconstruction draw the curves directly. Keep reference bitmaps outside the SVG and avoid automatic tracing.
- Place cubic Bézier nodes at significant turns. Align incoming and outgoing handles for a continuous tangent. Split an arc where a shoulder needs independent control. Preserve sharp tips where the tangent deliberately breaks.
- Define reusable contours in `defs`. Reference them with `use` for fills, shadow silhouettes and clipping boundaries. Use a continuous base fill under adjacent shading regions to prevent antialiased hairlines. Clip light to its object and shadows to their receiving surfaces.
- Order descriptive groups by depth, with separate groups for editable volumes, reflections and optional grain. Remove unused definitions and redundant geometry after checking references. Keep as much detail as fidelity needs, without budgets for paths, gradients or file size.

## Light in coordinates

- Use a linear gradient for a directional plane or long tonal transition. Use a radial gradient for a localized pool of light, rounded crown or soft hollow. Fit stops to measured transition widths. Fade to the same hue at zero opacity to avoid dark fringes.
- Use `objectBoundingBox` when paint should scale with each shape. Use `gradientUnits="userSpaceOnUse"` in shared canvas coordinates for aligned light, extended waves and cropped fabric. Reposition these gradients when moving contours independently.
- For an oblique reflection, start a user-space radial gradient at `cx="0" cy="0" r="1"`. A `gradientTransform="translate(80 40) rotate(-25) scale(24 5)"` gives an ellipse with those center coordinates, angle and radii. Adjust the footprint independently of the clipping shape.
- Layer translucent washes for local color. For a soft edge without blur, stack graduated strokes along a shared curve, broad and faint outside, narrower and stronger near contact. Offset toward the shadow and clip as needed. Overlapping strokes accumulate opacity even when each is faint. Inspect the combined result with texture disabled.
- Sample outward from contact to the recovered face on each receiver, including the darkest tile. A stroke displaced farther than its half-width can leave a light gap followed by a second dark band. Compare offset filled contours with graduated strokes at the same crop and lighting. Fills can close a hollow shadow or keep a ridge continuous. Strokes can soften a stepped fill stack. Check the result across surface boundaries and at final size.

## Renderer troubleshooting

Compare the same crop in the target renderer and another available renderer before reshaping a correct contour.

| Symptom | Check and correction |
| --- | --- |
| Highlight leaks past a clip | Some AppKit tests failed with `use` inside `clipPath` while others worked. Try explicit path data inside the clip. Keep it synchronized with the visible contour. |
| A straight stroke vanishes | Horizontal or vertical geometry may have a zero-area bounding box. Use solid paint or a user-space gradient. |
| Shadow missing or abruptly cut off | Check filter bounds and support. AppKit NSImage has omitted filter shadows. Try clipped elliptical shading or graduated strokes. |
| Seams, steps or stippling | Check adjoining fills, masks, opacity stacks and direct versus reduced output. Inspect the smooth version before adding grain. |
| Unsupported masks, transparency or transforms | Test explicit geometry, simple clips or supported shading. If raster delivery is allowed, supply a verified PNG alongside the editable master. Flag any unresolved direct SVG defect. |
