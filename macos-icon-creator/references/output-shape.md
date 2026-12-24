# Output Guidance

For a new concept, save one SVG and a concise JSON brief using [the brief schema](../schema/icon-brief.schema.json). Keep the brief consistent with the final artwork. For a targeted edit, return the updated artifact without requiring a new concept plan or redundant restatement.

Link to saved files and show a preview when the environment supports it. Use fenced source only when requested or when files cannot be delivered. Avoid dumping the full SVG alongside a file link.

Keep the response concise:

- Identify the chosen direction or material change and its rationale.
- Link the SVG and JSON brief, where applicable.
- State the renderer and sizes actually inspected, plus any material limitation.

Offer alternates when requested or when distinct directions would help resolve a real ambiguity. Do not expand a focused revision into a multi-concept exercise.

## macOS export

Check Apple's [app icon guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons/) and [Icon Composer workflow](https://developer.apple.com/documentation/xcode/creating-your-app-icon-using-icon-composer) for the target.

- **Standalone preview.** Allow for the visible edge and shadow. For a legacy macOS catalog, follow its Contents.json and create 1x and 2x slots at 16, 32, 128, 256 and 512 points. Preserve other platforms and appearance variants.
- **Icon Composer.** Work on the same 1024 square canvas for each named layer. Export aligned foregrounds without the preview mask, background or simulated glass effects. Set the background, lighting and depth in Composer. Check layer order, overlap, clear, tinted, light and dark previews where supported. Use PNG for unsupported SVG effects after comparing the results.
- **Verify.** Compile a temporary copy with the target's Xcode settings. Check the selected app icon name and resource membership. Inspect the resulting icon at actual size. An ICNS fallback may contain only a subset of resolutions and cannot establish every system appearance. Validate a built app in Finder and the Dock when authorized. Keep the original assets recoverable.

When a supplied proof is authoritative, preserve its pixels where possible and document any resampling. Keep proof-based exports separate from direct SVG tests. Round-trip a full ICNS family with `iconutil` and inspect the decoded slots. For precomposed artwork, check for double masking and extra specular effects before attempting a layered conversion.
