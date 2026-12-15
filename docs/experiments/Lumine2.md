# Lumine 2 standalone GGA profile

This is an opt-in gameplay profile. It uses the official Lumine 2 OpenAI-compatible
request/session protocol as the sole gameplay decision policy behind the pinned
official GGA runtime. The existing hybrid profile and Kaggle specialist routing are
unchanged.

Run the focused profile with:

```bash
.venv/bin/python -m gca.benchmark \
  --suite gga-practice --agent lumine2 --games blarglike \
  --benchmark-version V10.2.62-lumine2 \
  --duration-s 60 --workers 1 --artifact-profile diagnostic --abti-debug
```

The endpoint comes from `MODEL_API_URL` or `MODEL_BASE_URL`; the default is
`http://localhost:8000`. The profile calls `/health`, resets the server session at
episode start and transition, and holds one official game/mode system prompt constant
for all requests in an episode. Each request carries the current screenshot only;
the server retains reasoning history. Screenshots follow the official client policy:
preserve aspect ratio, cap at 1280×720, never upscale, and JPEG encode.

Each native slice becomes one validated official GGA sequence step with a 33 ms
duration. The final held state is retained until the next Lumine action replaces it;
no CPU, hybrid, tactical or lifecycle policy creates gameplay actions for this profile.

Gameplay score and ABTI evidence remain unvalidated until a live Lumine server and the
60-second Blarglike run have completed. The implementation profile identity is
`V10.2.62-lumine2`; it does not replace the current default benchmark profile. The
previous `V10.2.61-lumine2` label remains available for historical profile identity.
