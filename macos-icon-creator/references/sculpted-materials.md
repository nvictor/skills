# Modeling sculpted materials

Use the measured or chosen light direction throughout. Follow the cross section of each surface from light into shadow. Vary the width, color and sharpness of each transition with curvature and finish. The optional examples below live under [nvictor/icons](https://github.com/nvictor/icons/tree/main/concepts/Sculpted). Each directory pairs a reference and editable SVG with measurement notes and a review helper.

## Physical surfaces

- **Convex bodies.** Start with one uninterrupted silhouette and broad diffuse illumination. Turn the color toward the shaded side before introducing a thin return of reflected light along the far contour. Place a narrower specular highlight inside a wider reflection with the same tilt. Move both together when changing the light.
- **Rounded tiles.** Fit outer corners to their housing while allowing the inner corners their own radii. Leave recessed seams visible between raised faces. Build each crown with a soft rise, a bright rounded bevel and a faster fall into a dark lower edge. Check the width of the remaining channel after adding bevels.
- **Rolled edges.** Follow the ridge with a displaced darker undercut. Vary both across the curve. If a lip reads as a stripe, widen the curved shadow beneath it and check vertical sections at the center and ends.
- **Depth.** Use tight ambient occlusion in creases and short contact shadows at touching edges. A broad, softer cast shadow displaced away from the key describes elevation. Tint each for its receiver. If the darkest underlying form disappears, reduce the broad wash before strengthening local contact.
- **Recesses.** Under overhead light, darken the upper inner wall and catch light on the lower return. Keep the cavity floor distinct from the wall. Reverse the edge lighting for a raised crown. Preserve intentionally flat inlays when the reference calls for them.
- **Raised symbols on a housing.** Prefer a narrow, restrained contact shadow. Let the bevels describe the symbol’s thickness. If the symbol appears to hover, reduce the broad cast shadow’s opacity, offset and spread while keeping contact intact. Check projecting ends and openings at Dock sizes, where shadow buildup can obscure the housing. See the crop tool in `Framed/`.

Study [Alertmap](https://github.com/nvictor/icons/tree/main/concepts/Sculpted/Alertmap) locally in `Alertmap/` for shared tile contours, the continuous shell, separate lip and undercut, and shadows falling on different materials.

### Glass in a metal rim

Measure the lens opening independently of the outer rim. Compare widths at both ends of each axis, including the dark inner seat. Preserve the visibility of marks under the glass. Model transmitted color, a tapered near reflection and a displaced far arc separately. Give the metal its own narrower, brighter highlights and dark return. Follow the rim through the handle joint and inspect the narrow glint against the darkest contact.

Study `Queries/README.md` and `Queries/icon.svg` in the external collection above for the lens over ivory marks, the metal rim and the collar tucked behind it.

## Organic and translucent forms

- **Flow.** Plot the two sides independently. Use cubic arcs through the measured turns. Match tangent direction at smooth joins and vary handle length to control fullness and taper. Preserve intentional asymmetry in tip heights, reversals and narrowing. Let an interior contour explain which side folds over the other.
- **Transmission.** Carry saturated transmitted color through one continuous volume. Model luminous thin edges and deeper hollows locally. Uniformly lowering opacity can expose unrelated shapes behind the subject.
- **Folds.** Pair an open curved spine with a closed shading boundary. Synchronize common nodes. Add a broad soft shadow beneath the turn, clip the reflection to the lit side and taper the finest glint before the spine ends. If hollows bleach out, narrow the reflection and check which side receives it.
- **Layered environments.** Map intersections in depth order. Run a distant surface behind the subject and a nearer one across its base. Continue each wave underneath the next. Vary crest brightness along peaks and troughs and measure the falloff across them. Check three-way crossings for lost silhouette, stray gaps and shadows leaking onto the wrong plane.
- **Texture.** Test each surface independently. A subtle wash that enriches a dark environment may mottle a smooth pale subject.

Study [Mermaido](https://github.com/nvictor/icons/tree/main/concepts/Sculpted/Mermaido) locally in `Mermaido/` for offset turns, fold spines, one-sided reflections and overlapping crests.

## Characters and fabric

- **Pose.** Block the head, hair mass, shoulders and frame first. Estimate turn and roll from the eye line, relative eye widths, nose offset and exposed cheeks. Preserve perspective and crown clearance.
- **Expression.** Mark eye centers, widths, lower edges, lids, pupil positions and catchlight offsets. Measure brow angles and inner endpoints. Compare exposed skin at several columns between hair, brows, eyes and clothing. A small wedge or dark gap can determine the expression. Inspect the whole face at small size before evaluating fine shading.
- **Closed eyes and smiles.** Check the arc, endpoints and gap to each brow or cheek. Compare the mouth opening and corners before adding tongue or tooth highlights. Group moustache and beard masses separately and keep the smile readable where they meet. For a face built into the shell, shade sockets in the shell’s light.
- **Hair.** Map convergence points, individual lock tips, turns and overlaps. Separate rear locks from those crossing the face. Give each a distinct cross section with directional reflections following the sweep, a shaded underside and local contact on the next lock. Blend at the roots without closing characteristic notches.
- **Skin and eyes.** Model warm skin planes with soft recovery from fringe shadows. Keep glossy eye reflections localized and clear of unintended washes. Recheck gaze with glints reduced to their small-size appearance.
- **Fabric.** Build the collar opening behind the jaw, then the raised lip, underside and overlapping front fold. Carry shoulders through the frame. Place broad weak reflections at bends and a narrower accent over a taut ridge. Separate adjacent dark materials by value, hue and reflection width. Shorten overlapping shadows if the opening merges with the background.

Study [Kakashi](https://github.com/nvictor/icons/tree/main/concepts/Sculpted/Kakashi) locally in `Kakashi/` for facial negative space, the order of hair overlaps, matte cloth against glossy eyes and the sampling comparison.
