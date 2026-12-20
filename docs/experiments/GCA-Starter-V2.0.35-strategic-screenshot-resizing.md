# GCA Starter V2.0.35 — Strategic LLM screenshot resizing

## Change

- Strategic LLM screenshots above 800,000 pixels are proportionally resized using
  `sqrt(750000 / source_pixel_count)` and floored to integer dimensions.
- Screenshots at or below 800,000 pixels are passed at their original resolution.
- Resized copies are written to a separate temporary path and cached for reuse.
- CPU observation processing and the original screenshots retained in strategic
  debug evidence continue to use the unmodified source images.

## Validation

Focused regressions verify proportional resizing near 750,000 pixels, unchanged
source files, original-resolution handling at the threshold and use of resized
copies only in the strategic model call. No gameplay benchmark was run.
