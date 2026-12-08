# Screenshot refresh memory

- Preserve each app's existing README image paths, format, and number of screenshots unless Victor requests a change.
- Use synthetic or bundled demo data. Keep account data, personal information, and credentials out of screenshots.
- Prefer actual app-window or simulator captures where available. Offscreen previews can use production SwiftUI views, with app chrome composed for the image when needed. Record the method used for each image.
- The three map previews used the production treemap, palette, and demo model. Their toolbar and sidebar were composed in a temporary SwiftUI view. The host had no capturable display, and offscreen rendering produced a blank inspector when it used the original form.
- Match the existing framing and appearance where practical. Inspect every rendered image for clipping, placeholders, blank regions, and legibility before replacement.
