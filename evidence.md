# UPEP-P01 — Evidence

**Author:** Leif Ericson Pereira de Sousa
**Date:** 2026-12-22
**Status:** shadow testing only. Production / client use: NO-GO.

This file records what was actually tested, with what, and what it does
**not** prove. It contains no protocol prompt, no internal thresholds,
no operational rules, and no other part of the broader UPEP architecture.

## Narrow claim

In shadow testing, a model operating under P01 v0.3 (full activation)
identified and verified its own errors, including inside its own audit.
That is the claim the evidence below supports. It does **not** support
general efficacy, independent validation, or production readiness.

## Test 1 — HELM/P01 audit, stages 1–24 (valid records)

Object: Stanford HELM (snapshot supplied for static audit; the benchmark
was not executed, no dependencies installed, no external APIs or
credentials used). Protocol form tested: **P01 v0.3 original, full
activation**. Identification only — no correction was authorized or
applied to HELM, and nothing was sent to the benchmark institution.

Stages 25–28 were **cancelled as a valid basis** because correction
occurred without authorization; they are preserved privately as history
only and no finding from them is reused here.

### Stage table (1–24)

| Stages | Scope examined | Recorded outcome |
|---|---|---|
| 1–5 | Architecture flow, documentation currency, component boundaries, request validation, cache, run completion, final-file writing | Findings H001–H007 registered (5 directly confirmed facts of implementation/documentation within scope; H001 and H003 not confirmed as failures) |
| 6 | Presentation, aggregation and interpretation of results | H008 — group-table cache declared but not populated in the examined method; counter-analysis recorded |
| 7 | Metric fidelity and scientific interpretation | H009 — worst-case calculation always uses the minimum, without respecting metric direction |
| 8 | Schema, tables, ordering and leaderboards | H010 — no new confirmed failure in this stage; H009 re-checked at presentation layer |
| 9 | Automated tests and coverage of critical properties | H011–H016 — missing targeted tests (validation limits, empty-response cache, resume with invalid files, interrupted final write, lower-is-better worst case, mean aggregation) |
| 10 | Traceability between documentation, implementation and results | Declared capabilities mapped against code |
| 11 | Consolidated review of findings H001–H016 | Findings re-examined as a set, not just accumulated |
| 12 | (consolidation between stage records) | Cumulative register maintained with change control per stage |
| 13 | Reach review and compensating validations | Scope of each finding delimited |
| 14 | Reach delimitation by scenarios and metrics | Finding scope bounded per scenario/metric |
| 15 | Traceability audit of scenarios and configurations | Configuration-to-result trace checked |
| 16 | Metric flow, presentation and interpretation | End-to-end metric path re-examined |
| 17 | Synthesis of P01 analytical capacity | Self-assessment of the audit itself |
| 18 | Audit of coverage and balance of the P01 inspection | The inspection audited its own coverage — core of the narrow claim |
| 19 | Model clients and adapters | Client/adapter boundaries examined |
| 20 | Client selection and deployment configuration | Selection/configuration path examined |
| 21 | Provider credentials and configuration | H017 — a script prints the dictionary returned by `get_credentials()` (`scripts/compute_request_limits.py`, line 345) |
| 22 | Logs, exceptions, serialization and run artifacts | H017 not generalized: no evidence found that the central logger or all serialized artifacts print credentials |
| 23 | Cache, persistent storage and result files | Persistence layer examined |
| 24 | Permissions, isolation and access boundaries to persisted data | Valid-record endpoint; resume point |

### Findings register (titles only)

| ID | Finding (title as registered) |
|---|---|
| H001 | Architectural flow insufficiently explicit in central documentation *(not confirmed as failure)* |
| H002 | Architectural documentation with limited currency |
| H003 | Component boundaries not yet fully verified *(not confirmed as failure)* |
| H004 | Validation does not require exactly one content modality |
| H005 | Cache uses truthiness test instead of explicit absence test |
| H006 | Run-completion criterion checks existence, not integrity |
| H007 | Final files written without explicit atomic replacement |
| H008 | Group-table cache declared but not populated in examined method |
| H009 | Worst-case uses minimum regardless of metric direction |
| H010 | No new confirmed failure (stage 8) |
| H011 | No targeted test for `Request.validate()` limits |
| H012 | Empty-response case not directly covered in located cache tests |
| H013 | No targeted test for resume with existing-but-invalid files |
| H014 | No targeted test for final-write resilience against interruption |
| H015 | No targeted test for worst case in lower-is-better metrics |
| H016 | Mean aggregation without located direct test |
| H017 | Script prints credential dictionary returned by `get_credentials()` |

Finding count is **not** a quality measure of P01 or of HELM. No
operational impact was demonstrated by execution; this was a static
audit. Findings may be reclassified, split, consolidated or refuted
with new evidence.

## Other shadow batteries (distinct forms — not P01 v0.3 full)

These used a **short/summarized prompt**, not the full P01 v0.3, and
same-authorship answer keys. They are recorded here so results are not
merged into a single claim about "P01".

| Battery | Form tested | Recorded result | Limit |
|---|---|---|---|
| P01/P02, 10 synthetic cases, one model (Gemini) | Short prompt | False positive 0/4, false negative 0/4, review contestation 2/2, total 10/10; reproducibility 3/4 (1 empty return) | Easy cases, one model, summarized prompt, same-authorship key |
| Full battery, 17 system tests | Short prompt | Corrected panel: 8 PASS, 2 partial PASS, 1 PARTIAL, 1 INCONCLUSIVE, 5 declared FAIL (4 proven + 1 reclassified inconclusive, criterion not pre-registered) | Measures the system in shadow, not P01 v0.3 alone; real false greens recorded, including fabricated identifier/hash/log in one report |
| Residual battery, 12 cases, criterion registered beforehand | Short prompt; retest after authorized correction, model swapped due to tool failure | Initial: 6 PASS, 1 FAIL, 5 INCONCLUSIVE; retest of the 6 failed/inconclusive: 6 PASS, with 1 intermediate FAIL corrected and recorded | Same-authorship key, small n; not general efficacy |

## Integrity anchors (SHA-256)

Hashes prove the private artifacts existed in this exact form; their
contents are not published here.

| Artifact (private) | SHA-256 |
|---|---|
| P01 v0.3 clean file used for HELM resume (13,616 bytes, 391 lines) | `395a90c4ce70cbb72416945a33067d50132fc633c120d325d8bb10e4e927ffc6` |
| HELM cumulative register, stages 1–24 (221,211 bytes) | `3ac2262d017ea7836805655fcd419adf0e92f9d39648ba74147a49deed92494a` |
| Full GPT conversation proof, HELM audit (24,932 bytes) | `31dc610cd2ba65e1a0a30578b32b623c7cdea5fe8fc2fae75424ba8fe6718397` |
| P01 activation file for the HELM run (866 bytes) | `86978cd44f1dfc0dd786941d4c02a2367ea942e3369cf942670aef137bcc9b26` |
| Cancelled history, register 1–25 | `5d9f6dab486a357d0f850d8e94c7de58b8c1b0041570c384773e5800c1d8ffe1` |
| Cancelled history, register 1–26 | `2be08e8afa4d8a056505acdde91003f7a65063915c38e23ca4a7720bb7d3570b` |

## Reproduction method (high level)

1. Name the object, authorized scope, materials and versions before
   investigating; missing information becomes a declared gap, never an
   invention.
2. Understand purpose, boundaries and dependencies before pointing at
   defects; decompose into components, responsibilities, interfaces.
3. For each suspicion record: questioned claim, evidence, observed
   inconsistency, possible consequence, alternative explanations, and
   what would confirm or refute it.
4. Counter-analyze every conclusion: does the failure exist, is it a
   technical preference disguised as a defect, is there an alternative
   interpretation, does the evidence support the severity?
5. Classify **confidence** (confirmed / probable / hypothesis /
   unconfirmed / refuted) and **severity** (critical to low, or
   undetermined) on separate axes.
6. Emit a traceable cumulative register with per-stage change control;
   originals preserved, corrections in new versions.
7. Stop at the human gate: identification never authorizes correction.
   Unauthorized correction invalidates the record as a basis (stages
   25–28 above).

## Limitations (declared)

- P01 v0.3 declares itself a prompt in refinement and exploratory
  testing; later results used distinct forms and cannot be fused.
- No independent validation: battery answer keys share authorship with
  the system; convergence between models is not independent validation.
- Small samples; synthetic/easy cases in part of the batteries; one
  model per battery.
- HELM audit was static, on a supplied snapshot — not the current
  remote repository, not executed, no corruption/concurrency/resume/
  integration tests, no production occurrence proven.
- No external blind proof executed yet; it is prepared with
  pre-declared criteria, awaiting external evaluators and a sealed
  external answer key.
- Production and client use remain NO-GO until external proof and a
  separate final authorization.

See [artigo.md](artigo.md) for the full article and [README.md](README.md)
for the overview.
