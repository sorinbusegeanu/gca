# GCA Starter V3.1.6 Cavebots Objective Indicators

## Change

`GetHealth` now extracts Energy, Iron, Stone, and common gameplay resource
counters including battery, nutrients, health, lives, Wood, Gold, coins, Fuel,
Food, Water, Ore, Crystals, Ammo and Mana. It retains a recognized resource
label as an indicator when OCR does not read a numeric value, with `value: null`
and the source text, regions and bounding box preserved.

`GetScore` continues to return `missing` for screenshots that expose only named
resource counters. Numeric values attached to resource names are not treated as
standalone score lines.

## Validation

Focused OCR, typed tool, capability-health and version registry tests passed.
The regression covers Energy, Iron, Stone and Wood values, source bounding boxes,
an unreadable Iron amount, and missing score for resource-only text. No gameplay
benchmark was run; score impact is unvalidated.
