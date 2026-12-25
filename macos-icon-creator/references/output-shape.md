# Rendering and export

## Choose a raster path

The editable SVG master holds the geometry. A direct preview shows how a particular SVG renderer draws it at a given pixel size. A supersampled PNG captures a separate rendering decision. Keep them labeled and separate.

When an approved raster proof governs export, preserve its pixels at supplied sizes, verify source bytes and document any necessary resampling. Keep SVG experiments separate. When selecting a vector rendering path, compare three paths in the same renderer. Once approved, reproduce that path directly.

1. Render directly at each target size.
2. Render the SVG at the reference’s original canvas resolution, then reduce independently to each smaller target.
3. Render the SVG again at twice the source width and height, then reduce independently to the same targets.

With no raster source, choose and record a baseline raster size covering the largest delivery and test twice that size. A viewBox alone does not specify pixel resolution. Skip reductions that would require enlargement. Rendering a larger SVG pass requires rerasterizing the vectors. Enlarging a proof adds no detail.

Use one high-quality, alpha-aware Lanczos reduction from the selected master per output. Premultiply RGB by alpha before filtering and return to straight alpha for PNG. In Pillow use `master.convert("RGBa").resize((n, n), Image.Resampling.LANCZOS).convert("RGBA")`. Keep the exterior transparent and use mattes only for comparison. Compare identical crops and actual-size rows using [visual validation](style-checklist.md). Look for stippling, muddy shadow stacks, thinning glints, ringing, changed gaps and lost expression. Inspect smooth shading without grain first.

At each shared target compare half-alpha bounds and margins across direct, original-canvas and double-canvas paths. A faint fringe reaching the edge only after reduction can be Lanczos ringing. Check the direct contour and connected shadow falloff for an abrupt cutoff before diagnosing clipping. Inset solid bounds alone cannot rule out a clipped shadow.

If distributing SVG, inspect direct rendering even when reduced PNGs look clean.

For a convenient macOS thumbnail, run

```bash
qlmanage -t -s 512 -o /tmp /absolute/path/icon.svg
```

Check its canvas and matte. A Quick Look or browser preview establishes only that path.

## Optical normalization

Treat family sizing as a separate export decision. Keep the registered masters intact. Measure half-alpha bounds, margins and alignment on the [family sheet](style-checklist.md#family-sheets). Judge perceived weight in context, since a thin subject and a solid one can occupy the same box. Test scale and translation on comparison copies only. Show matched before and after views at Dock sizes, document each proposed transform and obtain approval before applying it to exports.

For an approved centered scale, map every point to `center + scale × (point − center)` on the original canvas. Transform the complete drawing, including shadows, once before rasterization. Keep the original viewBox and start every build from the unscaled source. Store overrides and an identity default in project configuration. Never fit to nonzero bounds or feed a transformed copy back into export.

## Package for the destination

Check Apple’s [app icon guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons/) and [Icon Composer workflow](https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer) for the target. Identify the selected icon name, resource membership and build settings. A catalog and a layered icon can share a name but contain different artwork. Preserve recoverable originals and stage separately.

- **Standalone PNG.** Include the intended visible edge, transparent margins and shadow. Check decoded dimensions and alpha.
- **Native asset catalog.** Follow the target’s Contents.json. For a legacy Mac appiconset fill 1x and 2x slots at 16, 32, 128, 256 and 512 points. Check all ten mappings, including shared pixel sizes. Preserve other platforms and appearance variants.
- **ICNS.** Build a full iconset and round-trip with `iconutil -c icns AppIcon.iconset -o AppIcon.icns` and `iconutil -c iconset AppIcon.icns -o decoded.iconset`. Inspect every decoded slot against its selected proof, including dimensions, alpha and visible pixels.
- **Layered Icon Composer artwork.** Align named layers on the same 1024 × 1024 canvas. Export foregrounds without the standalone mask, background or simulated glass. Configure background, depth and lighting in Composer. Compare overlap and layer order in light, dark, clear and tinted appearances where supported. Test PNG layers for unsupported SVG effects. Check precomposed art for double masking or extra specular effects before adopting a conversion.
- **Compiled application icon.** Compile a temporary copy with the target’s Xcode settings. Verify which resource actually won selection. Inspect the compiled result at actual size. An ICNS fallback can contain only a subset of resolutions and cannot verify every appearance. When authorized, validate the built app in Finder and the Dock. Distinguish these checks from simulations.

Record source hashes, transforms, renderer and resampler versions. Render twice and compare decoded pixels under equivalent conditions. Check unchanged siblings against native proofs and scaled ones against approved sizing proofs. For shared dimensions compare every slot. If encoding shifts colors, examine alpha and composites on black and white, especially the smallest ICNS entries. Distinguish hidden RGB from visible drift. Verify the staged inventory before handoff.
