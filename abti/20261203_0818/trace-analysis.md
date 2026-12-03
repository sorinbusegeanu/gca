# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run follows its declared version profile and the standard 300-second protocol.
Observed: Configuration matches the standard benchmark profile.
Value: `{"agent": "hybrid", "benchmark_version": "V8.1d-run2", "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored games: 4/4.
Value: `{"covered": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "missing": []}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07828033859724001, "errors": [], "expected_aggregate": 0.07828033859724001}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}, {"classification": "controlled_comparison", "compatible": true, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 47381, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `[{"dropped": 0, "events": 12009, "instrumentation_overhead_s": 0.34957618941552937, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 60353431, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12741, "instrumentation_overhead_s": 0.35711208466091193, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 59411952, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 12380, "instrumentation_overhead_s": 0.3546279645524919, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 63024068, "write_errors": 0, "writer_terminated": true}, {"dropped": 0, "events": 10247, "instrumentation_overhead_s": 0.22614322532899678, "queue_capacity": 4096, "saturation": 0, "trace_bytes": 41556063, "write_errors": 0, "writer_terminated": true}]`

### R-01 — Screenshot capture latency: WARNING
Expected: Capture latency stays within the configured threshold.
Observed: 1 latency samples are invalid or exceed 0.500s.
Value: `{"count": 5921, "mean_s": 0.0687334127681135, "p95_s": 0.118259, "threshold_s": 0.5}`
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `96d9667d706345e8a642326f342686b7` at `1.3279s`.

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5921, "mean_s": 0.04663998260428981, "p95_s": 0.06947, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4460, "mean_s": 0.20364096626481318, "p95_s": 0.21789631599676795, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: WARNING
Expected: No decision boundaries are missed.
Observed: 75 decision boundaries were missed.
Value: `{"attribution": [{"clock": "recorded", "event_id": "844db122f39445a19af1fdf7536e7db4", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:233", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:232"}, {"clock": "recorded", "event_id": "7b24e0bcdc1545868f85289d5f7381b3", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:331", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:330"}, {"clock": "recorded", "event_id": "00810cd94c044eb59b821628eed212fd", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:380", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:379"}, {"clock": "recorded", "event_id": "9f834bf28f6240eda1473ecc7c45b4b4", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:442", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:441"}, {"clock": "recorded", "event_id": "19f19449028e4b509573b94aa937b6ec", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:479", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:478"}, {"clock": "recorded", "event_id": "12b22b614504470a8239050bd9e4b978", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:590", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:589"}, {"clock": "recorded", "event_id": "8412718a656f46ed896ba682ca270176", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:644", "phase_overlap": {"cpu": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:643"}, {"clock": "recorded", "event_id": "80f796822052450298e6c7d0d6debd41", "game": "asteroid_capitalist", "missed": 1, "observation_id": "20261203_0818_r01_asteroid_capitalist:872", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_asteroid_capitalist:871"}, {"clock": "recorded", "event_id": "d454fc8fc23f4daa82a55fa787dea636", "game": "cavebots", "missed": 5, "observation_id": "20261203_0818_r01_cavebots:1", "phase_overlap": {"startup_capture": 5}, "previous_observation_id": "20261203_0818_r01_cavebots:0"}, {"clock": "recorded", "event_id": "2ca3ad75512f4a6eaec1822357d986a9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:18", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:17"}, {"clock": "recorded", "event_id": "19f647efbbe241ab93cc3c40cb1b68ab", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:27", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:26"}, {"clock": "recorded", "event_id": "de42ac0a3d92452da44203f006e8a65a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:51", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:50"}, {"clock": "recorded", "event_id": "465eba9575f6491c886bbdbf62259bf0", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:178", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:177"}, {"clock": "recorded", "event_id": "e12a92f76b904a579e8fe7b1b8b33d6b", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:193", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:192"}, {"clock": "recorded", "event_id": "e46aedfc567447b6aa5da34444e81a34", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:204", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:203"}, {"clock": "recorded", "event_id": "a3ce334f59e1449c90560faea1810b20", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:205", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:204"}, {"clock": "recorded", "event_id": "6335a92b304d4749aa8420082bdbee5e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:207", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:206"}, {"clock": "recorded", "event_id": "7cbaa4cedfd9496d82a8e34a1c4d3f5e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:215", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:214"}, {"clock": "recorded", "event_id": "3bb7e78ca8de468495d5faab14e42383", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:216", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:215"}, {"clock": "recorded", "event_id": "81adcb51ed53493fa09694258553a791", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:294", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:293"}, {"clock": "recorded", "event_id": "0ad74576f5c34c3d9c1683d401c17789", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:298", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:297"}, {"clock": "recorded", "event_id": "ea0d430517f342cd848610f1c4fd7f11", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:299", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:298"}, {"clock": "recorded", "event_id": "12e26a0b95e94b27b70563cd58a8156e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:308", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:307"}, {"clock": "recorded", "event_id": "2aba4fd7059e45aea942cf8f407bef45", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:311", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:310"}, {"clock": "recorded", "event_id": "304b269b18f84c33a388c6790dfb3410", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:312", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:311"}, {"clock": "recorded", "event_id": "2a98d102107a4f5f912118ddd8ed003c", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:367", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:366"}, {"clock": "recorded", "event_id": "a98c3c4a9d4c496b9256fc8a223e5ccc", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:597", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:596"}, {"clock": "recorded", "event_id": "595768dbff874e4c9d14f1be03b63614", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:629", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:628"}, {"clock": "recorded", "event_id": "081a6c6bd4a749fe860c0a600f0dcd16", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:703", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:702"}, {"clock": "recorded", "event_id": "a830f4e2299c4ab592e15c835e0e961d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:709", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:708"}, {"clock": "recorded", "event_id": "2dc8e7dac0f748dcb621a7ffd10d13ee", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:720", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:719"}, {"clock": "recorded", "event_id": "140e2ae00efd4d16988cba8abee94848", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:727", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:726"}, {"clock": "recorded", "event_id": "2fb79621e4984fecaf64d1bb6e5f8030", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:729", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:728"}, {"clock": "recorded", "event_id": "b5f605a290d04416af9c36598c9d8c0e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:731", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:730"}, {"clock": "recorded", "event_id": "a42d6411b4fe47939db46223cdf7c268", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:752", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:751"}, {"clock": "recorded", "event_id": "ec7a67ec80c54787afe8b43f8577a50a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:755", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:754"}, {"clock": "recorded", "event_id": "463d046167e04aae96ee72e4f0a4d815", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:763", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:762"}, {"clock": "recorded", "event_id": "bff258072af7429da2f504bb95ebd09e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:799", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:798"}, {"clock": "recorded", "event_id": "51ce2d1fb0b943348ee5b5ded307dd05", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:802", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:801"}, {"clock": "recorded", "event_id": "f693325234aa4794b1e31d982eaafc0e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:816", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:815"}, {"clock": "recorded", "event_id": "78921edaeed540a080d110a1f77d219a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:818", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:817"}, {"clock": "recorded", "event_id": "158f627a8e4e48949282d2953d507231", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:829", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:828"}, {"clock": "recorded", "event_id": "d3c14f59ed114632bf89e13638ea9bb8", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:841", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:840"}, {"clock": "recorded", "event_id": "d5c7b546366947899b57bef69384e5c7", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:845", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:844"}, {"clock": "recorded", "event_id": "a32307de540240d7b0b91f4dfc94ddb6", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:847", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:846"}, {"clock": "recorded", "event_id": "ebc70fbf2cf2462aa66ff559c175dcb9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:857", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:856"}, {"clock": "recorded", "event_id": "28f79bd63a234bf58423c24f88f2bcef", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:861", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:860"}, {"clock": "recorded", "event_id": "dc5cd57af7924e7cb73438bc4e6de703", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:867", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:866"}, {"clock": "recorded", "event_id": "5e64a03998134d7fabe2b3a7d8454d65", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:870", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:869"}, {"clock": "recorded", "event_id": "d759b011b7034101a0314875ec05c6eb", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:881", "phase_overlap": {"hybrid_arbitration": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:880"}, {"clock": "recorded", "event_id": "8222eec0686f42388b69da2ac37feda3", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:883", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:882"}, {"clock": "recorded", "event_id": "ce14143afd4b4ecfa72f23d85877ea9d", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:894", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:893"}, {"clock": "recorded", "event_id": "89d304ab24e048d3a49e1cd9bc14b280", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:897", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:896"}, {"clock": "recorded", "event_id": "e000bcd4ca174491ac8871c235f0ccb2", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:904", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:903"}, {"clock": "recorded", "event_id": "eb6b1937347a4698b5373315887557c1", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:910", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:909"}, {"clock": "recorded", "event_id": "4faa4b97bbf14c329e9d46434aa0ec7e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:913", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:912"}, {"clock": "recorded", "event_id": "2cd3bd428390429ab21f692653afc148", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:920", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:919"}, {"clock": "recorded", "event_id": "34800ea3915d48818304fb1b4c6901ef", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:944", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:943"}, {"clock": "recorded", "event_id": "ec7ba40623ef422fb40745f36123c53e", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:949", "phase_overlap": {"unresolved": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:948"}, {"clock": "recorded", "event_id": "e468d0f73a04402a93b1388166efd9aa", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:969", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:968"}, {"clock": "recorded", "event_id": "6fb8039a2e7046db9fe19c306c350ebe", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:990", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:989"}, {"clock": "recorded", "event_id": "470acd4aeea1481bb40267dcb16a8bb6", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:994", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:993"}, {"clock": "recorded", "event_id": "7e6c4acbb2bc462391f53806ae2f1fd9", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1006", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1005"}, {"clock": "recorded", "event_id": "26ce05220fda483aa90ed85083c1f84c", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1012", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1011"}, {"clock": "recorded", "event_id": "d2a0407f5a9d44938a1f6df0142fca09", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1170", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1169"}, {"clock": "recorded", "event_id": "b6f6db8bd1754e75ac9771ac694940b5", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1282", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1281"}, {"clock": "recorded", "event_id": "c8e23a53c32d4941ad6018bbc11297aa", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1296", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1295"}, {"clock": "recorded", "event_id": "7278ace918b844679abab2876981f321", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1303", "phase_overlap": {"decision": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1302"}, {"clock": "recorded", "event_id": "99d06d0ff85d4db1ad114fefffd5fcce", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1304", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1303"}, {"clock": "recorded", "event_id": "25230c5201a24d1eb8cef6db98ac9016", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1315", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1314"}, {"clock": "recorded", "event_id": "1c585962bbdf45dea98c032925e4fb3a", "game": "cavebots", "missed": 1, "observation_id": "20261203_0818_r01_cavebots:1414", "phase_overlap": {"recognition": 1}, "previous_observation_id": "20261203_0818_r01_cavebots:1413"}], "count": 75}`
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `844db122f39445a19af1fdf7536e7db4` at `47.001026912010275s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `7b24e0bcdc1545868f85289d5f7381b3` at `66.80046716498327s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `00810cd94c044eb59b821628eed212fd` at `76.80216401198413s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `9f834bf28f6240eda1473ecc7c45b4b4` at `89.40088887998718s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `19f19449028e4b509573b94aa937b6ec` at `97.01231060700957s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `12b22b614504470a8239050bd9e4b978` at `119.40076822499395s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `8412718a656f46ed896ba682ca270176` at `130.40217550998204s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `80f796822052450298e6c7d0d6debd41` at `176.20165670799906s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `d454fc8fc23f4daa82a55fa787dea636` at `1.400993463001214s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `2ca3ad75512f4a6eaec1822357d986a9` at `5.000951965979766s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `19f647efbbe241ab93cc3c40cb1b68ab` at `7.000468146987259s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `de42ac0a3d92452da44203f006e8a65a` at `12.011165316973347s`.

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure, unexpected cancellation or response parsing failure occurred.
Value: `{"failed_requests": 0, "parse_failures": 29}`
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `06559798dd264a74890a158c34335f84` at `300.5800617230125s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `eacd535c5b7045d38941126c8e6b99b8` at `300.5800799370045s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `2a57d4eadb0f42daa93d7a9bf469ebe1` at `300.5800978509942s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `dbcd2e7110e747b0b92351f56020b436` at `300.5801347300003s`.
Evidence: `episodes/20261203_0818_r01_asteroid_capitalist/trace.jsonl` event `d525d5dba26f4f65ba3e157aef328428` at `300.5808759400097s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `4250b710e6ff4311b409372b831e7355` at `300.3177755890065s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `26ff6678c49445779d6c9f8bd0b724a0` at `300.3177993740246s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `ee00bc1029c34057ba6aaad813d1721d` at `300.3178223569994s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `6c87e860cc6c4fbab87cd16e35915e91` at `300.31784485900425s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `062c51c3c7804d308d79e52c8a16ce38` at `300.3178669110057s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `c3c6f4f2508c4a128bcfc2449121ccfa` at `300.317890085018s`.
Evidence: `episodes/20261203_0818_r01_cavebots/trace.jsonl` event `3e37df2b452949898bf41ab43dc17a50` at `300.3179357199988s`.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded requests and proposals reconcile to response/lifecycle events.
Value: `{"missing_terminals": [], "proposals": 76, "requests": 109, "responses": 109, "unmatched": 0}`

### R-08 — Input ownership and cleanup: WARNING
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Inputs remained held at the end of recorded trace.
Value: `{"held_at_end": {"20261203_0818_r01_off_line": ["ArrowDown"]}, "owner_conflicts": 0}`

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1491, "lifecycle_samples": 1491, "recovery": {"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 2}}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 1, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 1, "successful_transitions": 0, "transitions": 2}}, "cavebots": {"decision_count": 1432, "lifecycle_samples": 1432, "recovery": {"confirmed_lifecycle_dispatches": 0, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 0, "recovery_failures": 0, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 0, "successful_transitions": 0, "transitions": 1}}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": {"confirmed_lifecycle_dispatches": 3, "failed_lifecycle_dispatches": 0, "recovery_exhaustions": 1, "recovery_failures": 1, "recovery_program_attempts": 0, "restart_attempts": 0, "start_attempts": 3, "successful_transitions": 0, "transitions": 2}}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
Value: `{"asteroid_capitalist": {"completed_actions": 1047, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1491, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1242, "effective_actions": 1047, "physical_inputs": 2760, "selected_decisions": 1491}, "blarglike": {"completed_actions": 1492, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 7, "dispatched_actions": 1492, "effective_actions": 1492, "physical_inputs": 2984, "selected_decisions": 1493}, "cavebots": {"completed_actions": 866, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1431, "cpu_suppressed_by_lifecycle": 0, "dispatched_actions": 1257, "effective_actions": 866, "physical_inputs": 3331, "selected_decisions": 1432}, "off_line": {"completed_actions": 466, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 21, "dispatched_actions": 467, "effective_actions": 466, "physical_inputs": 1479, "selected_decisions": 1481}}`

### F2-02 — Screenshot freshness: PASS
Expected: Decision starts within 200 ms after capture completion.
Observed: Verified 5921 of 5921 eligible samples. 0 violated the rule.
Value: `{"eligible": 5921, "verified": 5921}`

### F5-03 — Proposal freshness: PASS
Expected: Recorded acceptance age is within its configured budget.
Observed: Verified 73 of 73 eligible samples. 0 violated the rule.
Value: `{"eligible": 73, "verified": 73}`

### F6-03 — Macro horizon: INSUFFICIENT_EVIDENCE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: PASS
Expected: Supported completed commands have a matching physical dispatch.
Observed: Verified 2565 of 2565 eligible samples. 0 violated the rule.
Value: `{"eligible": 2565, "verified": 2565}`

### F9-04 — Rejection penalty attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: Verified 0 of 0 eligible samples. 0 violated the rule.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: PASS
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 68}`

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 105, "games": {"asteroid_capitalist": {"count": 19, "median_s": 7.604399, "p95_s": 25.43322}, "blarglike": {"count": 29, "median_s": 6.484351, "p95_s": 10.525121}, "cavebots": {"count": 27, "median_s": 8.29159, "p95_s": 16.244092}, "off_line": {"count": 30, "median_s": 6.1669055, "p95_s": 8.927337}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: PASS
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded distinct observation screenshot references.
Value: `{"failed_references": [], "inspected": 5921, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.5.
Value: `{"asteroid_capitalist": {"fraction": 0.4213074696866584, "lifecycle_s": 299.6123, "observed_s": 126.2289}, "blarglike": {"fraction": 0.995455516536926, "lifecycle_s": 299.57199999999995, "observed_s": 298.21059999999994}, "cavebots": {"fraction": 1.0, "lifecycle_s": 298.5463, "observed_s": 298.5463}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6042, "observed_s": 0}}`

### E-02 — Recovery exhaustion: WARNING
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: Observed state duration fraction, threshold 0.25.
Value: `{"asteroid_capitalist": {"attempts": 0, "fraction": 0.0, "lifecycle_s": 299.6123, "observed_s": 0, "successful_transitions": 0}, "blarglike": {"attempts": 0, "fraction": 0.0, "lifecycle_s": 299.57199999999995, "observed_s": 0, "successful_transitions": 0}, "cavebots": {"attempts": 0, "fraction": 0.0, "lifecycle_s": 298.5463, "observed_s": 0, "successful_transitions": 0}, "off_line": {"attempts": 0, "fraction": 0.9859941883324734, "lifecycle_s": 299.6042, "observed_s": 295.408, "successful_transitions": 0}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Not applicable | F1-01 | NOT_APPLICABLE |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Covered | F2-01 | PASS |
| F2-02 | Screenshot freshness at decision time | Partial | F2-02 | PASS |
| F2-03 | Repeated or frozen screenshots | Unimplemented | — | — |
| F2-04 | Black, blank or loading-screen persistence | Unimplemented | — | — |
| F2-05 | Visual feature validity and numerical bounds | Unimplemented | — | — |
| F2-06 | Scene-change detection consistency | Unimplemented | — | — |
| F2-07 | Visual detection confidence and coverage | Unimplemented | — | — |
| F2-08 | Visual processing latency and missed observations | Unimplemented | — | — |
| F3-01 | Episode and scene isolation of world state | Unimplemented | — | — |
| F3-02 | Observation provenance of stored facts | Unimplemented | — | — |
| F3-03 | Stale world-state information | Unimplemented | — | — |
| F3-04 | Contradictory structured knowledge | Unimplemented | — | — |
| F3-05 | Confidence updates and supporting evidence | Unimplemented | — | — |
| F3-06 | Temporal consistency of tracked entities and state | Unimplemented | — | — |
| F3-07 | Relevant memory retrieval and context duplication | Unimplemented | — | — |
| F4-01 | Action-effect attribution to actual executed inputs | Unimplemented | — | — |
| F4-02 | Input-to-effect temporal consistency | Unimplemented | — | — |
| F4-03 | Repeated mechanics experiments without new evidence | Unimplemented | — | — |
| F4-04 | Mechanics claims with supporting observations | Unimplemented | — | — |
| F4-05 | Contradictory mechanics hypotheses | Unimplemented | — | — |
| F4-06 | Predicted versus observed action effects | Unimplemented | — | — |
| F4-07 | Utilization of previously confirmed mechanics | Unimplemented | — | — |
| F5-01 | Strategic request trigger validity | Unimplemented | — | — |
| F5-02 | Event deduplication and cooldown effectiveness | Unimplemented | — | — |
| F5-03 | Strategic proposal freshness | Partial | F5-03 | PASS |
| F5-04 | Strategic proposal applicability | Unimplemented | — | — |
| F5-05 | Strategy lifetime and premature replacement | Unimplemented | — | — |
| F5-06 | Objective and strategy churn | Unimplemented | — | — |
| F5-07 | Guidance references valid action candidates | Unimplemented | — | — |
| F5-08 | Expected outcomes are subsequently assessed | Unimplemented | — | — |
| F5-09 | Actual influence of strategic guidance | Unimplemented | — | — |
| F5-10 | Strategy continuation, replacement and recovery effectiveness | Unimplemented | — | — |
| F6-01 | Macro response contract validity | Unimplemented | — | — |
| F6-02 | Macro compilation correctness | Unimplemented | — | — |
| F6-03 | Macro timing and execution horizon | Missing evidence | F6-03 | INSUFFICIENT_EVIDENCE |
| F6-04 | Macro activation and rejection reasons | Partial | F6-04 | PASS |
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | PASS |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | WARNING |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | WARNING |
| F7-03 | Screenshot capture latency | Covered | R-01 | WARNING |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | WARNING |
| F7-07 | Intended versus dispatched input consistency | Partial | F7-07 | PASS |
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
| F7-09 | Key and mouse release correctness | Partial | R-08 | WARNING |
| F7-10 | Action duration and repeat timing | Unimplemented | — | — |
| F7-11 | Fallback execution after failures | Unimplemented | — | — |
| F7-12 | Episode termination and runtime resource cleanup | Unimplemented | — | — |
| F8-01 | Assessment availability and coverage | Unimplemented | — | — |
| F8-02 | Reward validity and numerical bounds | Unimplemented | — | — |
| F8-03 | Reward attribution to executed actions | Unimplemented | — | — |
| F8-04 | Reward correlation with evaluator-side progress | Unimplemented | — | — |
| F8-05 | Positive rewards during objective regression | Unimplemented | — | — |
| F8-06 | Negative rewards during objective improvement | Unimplemented | — | — |
| F8-07 | Potentially false stagnation assessments | Unimplemented | — | — |
| F8-08 | Strategy success and failure evidence | Unimplemented | — | — |
| F8-09 | Assessment horizon adequacy | Unimplemented | — | — |
| F8-10 | Consistency between expected and observed outcomes | Unimplemented | — | — |
| F9-01 | Learning updates supported by actual execution | Unimplemented | — | — |
| F9-02 | Repeated ineffective actions | Unimplemented | — | — |
| F9-03 | Repeated unsuccessful strategies | Unimplemented | — | — |
| F9-04 | Penalty applicability and contextual consistency | Missing evidence | F9-04 | INSUFFICIENT_EVIDENCE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Partial | R-07 | PASS |
| M-02 | Response contract and schema validity | Partial | R-06 | WARNING |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | WARNING |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | PASS |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | PASS |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


