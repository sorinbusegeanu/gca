# GCA Starter V2.0.19 — Compact run folders

Generated GCA Starter run IDs now use the format
`v<version-without-dots>-<UTC timestamp>-gcastarter`, for example
`v2019-20261220_123456-gcastarter`. The ABTI mirror uses the same run ID directly
instead of appending the full benchmark profile string. Collision suffixes remain
available for non-empty existing destinations.

Targeted folder naming and debug publisher tests pass. No gameplay benchmark was
run.
