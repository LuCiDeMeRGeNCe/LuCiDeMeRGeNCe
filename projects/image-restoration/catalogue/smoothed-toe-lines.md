# Smoothed Toe Lines

**Status:** Initial descriptor; not an implemented plugin.

## Intent
Restore elegant, coherent toe contours where bracing, buckling or awkwardly drawn lines detract from the intended portrayal, particularly in heels or squatting poses. Preserve intentional anatomy, pressure, perspective and artistic style. Do nothing when the toes already satisfy the selected aesthetic or when improvement is uncertain.

## Recognition and interpretation
Ask Capture to identify toe contours, nails, free endpoints, structural anchors, crossings, occlusions and weight-bearing cues. Distinguish genuine pose-dependent curvature from unwanted irregularity. Consider the entire toe group and the attainable quality of this run.

## Guidance to instruments
- **Mask area:** isolate the offending stroke and its edge pixels; protect nails, adjacent contours and junctions. Use partial masks or abstain when boundaries are uncertain.
- **Colour and texture:** sample nearby skin for removal and comparable strokes for reconstruction; respect local shading and texture.
- **Geometry:** prefer a smooth, tapered curve (e.g. cubic Bézier). Preserve structural anchors and avoid overlays. Consider shortening by about 20% at the free endpoint only when appropriate.
- **Feather and edge:** match attainable global line width, crispness and antialiasing. Avoid halos, gaps and conspicuous differences from neighbouring strokes.
- **Underlay:** restore local continuity; allow Unmottler to reconcile residual colour discontinuities without erasing intentional shading.

## Suggested styles
Faithful: minimal correction, retaining pose and original line character.
Elegant: smoother curvature and restrained shortening.
Clean cel: more uniform stroke edges and colour regions when the whole image supports that finish.

These are adaptable recommendations, not fixed parameters. Capture and Masker should receive only the relevant guidance for the current run. Print operates within their established geometry and protected boundaries.

## Review
Compare against the original and neighbouring toes. Reject nail overlap, disconnected anchors, implausible geometry, halos or inconsistent line treatment. Reduce group-level aggressiveness or roll back when necessary. Prefer no change over an uncertain improvement.

## Role of the catalogue
This descriptor is designed for AI-led assembly and interpretation under human-selected aesthetic intent. It combines visual knowledge, practical techniques and review criteria into a compact, reusable contribution. Implementations may improve independently. Recommendations are provisional engineering guidance, not validated research findings.
