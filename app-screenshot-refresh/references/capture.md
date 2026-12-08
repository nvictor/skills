# Capture methods

## Inventory and staging

Find README image references and identify the app target from its Xcode project or workspace. Include tracked assets and current worktree edits in the inventory. Record the original image dimensions and format, appearance, and view shown. Stage captures in a temporary directory and keep a mapping from each staged file to its README path.

## macOS

Launch the built app with its demo configuration and capture the app window when a display is available. If window capture is unavailable, use SwiftUI `ImageRenderer` with the actual app views, model, and palette where supported. Use lightweight SwiftUI views for native window chrome, forms, or controls that do not render offscreen. Identify these outputs as rendered previews.

The [map preview template](map-preview.swift.template) preserves the composition used for Alertmap, Logmap, and Tracemap. It is specific to those three apps. Replace `APP_CORE` with the app's core module, compile that module as a static Swift library, then compile the generated renderer with the app's `AppModel.swift`, `Palette.swift`, and `TreemapCanvas.swift`. Keep the build outputs in the staging directory. Run the renderer with `<output.png> --demo`. It uses a 2× scale and selects the Latency view for Tracemap.

## iOS

Build and install the target in a simulator. Match the existing screenshot's device class, orientation, and appearance. Open the equivalent view with demo data, let it settle, and capture the screen.

```sh
xcrun simctl io booted screenshot "$staging_dir/preview.png"
```

Use the simulator UDID in place of `booted` when multiple simulators are running. Record missing fixtures, unavailable runtimes, or app-specific setup as blockers if they prevent a representative capture.

## Batch verification

Open each image at normal README width and inspect it at full resolution. Check the format and dimensions, confirm the image depicts the intended app state, and verify the relative README link resolves. Review the final repository diff for each app after replacement.
