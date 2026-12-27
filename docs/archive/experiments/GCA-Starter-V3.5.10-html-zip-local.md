# GCA Starter V3.5.10 — keep HTML downloads with the experiment

The `--html` run still creates one standalone screen and prompt history page
and its ZIP download for each game. Both files now live under
`data/experiments/<run>/html/<game>/`. The runner no longer copies the ZIP into
the ABTI artifact directory, and `html_download` in `sysout.md` points to the
experiment-local archive. The latest HTML page continues to be served on port
8089.

The focused CLI regression verifies that the ZIP exists in the experiment
folder and is absent from ABTI. No gameplay benchmark was run.
