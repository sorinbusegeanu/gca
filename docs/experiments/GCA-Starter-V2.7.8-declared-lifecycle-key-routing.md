# GCA Starter V2.7.8 — Declared lifecycle key routing

## Scope

Use public controls that declare lifecycle keys consistently across the four
official practice games. Keep each declared lifecycle key in start/restart
handling and out of ordinary CPU-generated gameplay scripts. Games without a
declared lifecycle key keep the existing detection and gameplay selection path.

## Changes

- Generic lifecycle keys are registered as candidates for both start and
  restart handling; explicitly role-specific start and restart keys retain
  their existing priority.
- When lifecycle keys are declared, the lifecycle controller uses those keys
  as its only key candidates. It does not offer common-key or mouse-script
  fallbacks, and the strategic prompt contains no lifecycle script options.
- CPU library scripts and explorer-generated scripts containing a declared
  lifecycle key are excluded from gameplay arms.
- Strategic recommendations and newly generated scripts containing those keys
  are not queued for gameplay. Strategic lifecycle recommendations are ignored
  when a declared lifecycle key is available.
- The standard benchmark runtime declarations resolve to no lifecycle keyboard
  keys for Asteroid Capitalist or Cavebots, `r` for Blarglike, and `Space` for
  Off Line. Mouse-based start/restart controls continue through visual
  lifecycle detection.

## Validation

Focused tests cover lifecycle-key filtering for CPU and strategic scripts,
preservation of the no-lifecycle path, and parsed declarations for all four
official practice games. The GCA Starter script and GGA adapter suites pass.
Initial engine startup observations were captured for all four games in this
work session. No gameplay benchmark was run; score impact is unvalidated.
