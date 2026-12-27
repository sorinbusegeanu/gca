# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1)

**Counts by severity**

critical (1)

**Counts by target version**

V4.0.0-GCA-Starter (1)

## Current-version corrections

### V400-01 — PP-OCR worker failure stops gameplay decisions

**Consolidated issue IDs**

V400-01

**Related findings / functional areas / groups**



**Category**

DEFECT

**Severity**

critical

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The enabled PP-OCR worker reports the same inference error, `NotImplementedError: ConvertPirAttribute2RuntimeAttribute not support [pir::ArrayAttribute<pir::DoubleAttribute>]`, at observation gga-1:blarglike:52 (event 2120cb5096424903bdee053be22ca15d). Subsequent decision failures repeatedly record `PPOCRServiceError` and `fallback: return skip action`, including event a6190aa35ab545d38f84ae8dd43b873d. The run records one physical input, zero effective actions, and normalized score 0.0. The first failed worker result is followed by an action, but the repeated errors prevent later decisions from proceeding normally.

**Source functions**

agents/_gcastarter/ppocr_service.py:worker inference and error reporting (_report_worker_state); agents/gga_adapter.py:2555-2572 (pending decision exception handling)

**Root cause**

The PP-OCR worker’s configured inference path raises an unsupported Paddle runtime conversion error. PPOCRServiceError then escapes the adapter’s pending-decision handling and is converted into skipped gameplay decisions, so the enabled OCR-dependent agent path cannot continue.

**Roadmap milestone**

Unresolved

**Recommended target version**

V4.0.0-GCA-Starter

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

not_required

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

No issues recorded.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 1 | 0 | 0 |

### blarglike evidence details

