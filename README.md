# UPEP-P01 — Systematic AI Failure Identification

**Author:** Leif Ericson Pereira de Sousa

An evidence-based protocol for detecting and classifying model failures, operating around the model — no weight retraining.

## What this is

Language models produce fluent answers even when they are wrong, and fluency hides the error: the *false green* — the appearance of correctness without correctness.

UPEP-P01 is a systematic failure-identification protocol. It forces analysis to separate:

- evidence from inference,
- confidence from severity,
- identification from correction and authorization.

## Narrow claim

In shadow testing, a model operating under P01 identified and verified its own errors, including inside its own audit (HELM/P01 records 1–24; records 25–28 were cancelled because correction occurred without authorization).

This repository does **not** claim general efficacy or independent validation. All tests were run in shadow, with declared limits. See [artigo.md](artigo.md) for the full article and [evidence.md](evidence.md) for the stage table, shadow batteries, integrity anchors, and limitations.

## What is not here

This is a public overview only. It does not contain the full protocol prompt, internal thresholds, operational rules, or the broader UPEP architecture. Identification under P01 never authorizes correction — that requires a separate human decision.

## Status

- P01 v0.3: in refinement and exploratory testing.
- Production / client use: NO-GO until external blind proof and separate final authorization.
- Next step: external blind test with an independently authored answer key.

## License

Licensed under the MIT License (see [LICENSE](LICENSE)).
