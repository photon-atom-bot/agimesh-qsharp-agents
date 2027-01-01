---
name: agimesh-qsharp-agents
description: Use when editing, reviewing, or validating this repository’s Q# reference snapshot for numeric readiness triage, RAG compatibility, profiles/capabilities, or consensus, especially syntax/static checks and benchmark-related work.
---

# agimesh-qsharp-agents

## Repository role

Treat this repository as a consumer-side Q# reference snapshot for numeric readiness triage, RAG compatibility, profiles/capabilities, and consensus. It is not documented as an autonomous agent or a standalone executable package. The snapshot under `upstream/AGIMesh.QSharp/Agents/` is documented as copied from `alexandrepedrosaai/Windows-AGI-Mesh` at commit `6f2aef13e5d1c9a573dbf62b6fb4cacfe61e659a`; it is not a demonstrated GitHub dependency. Preserve the existing provenance and license notice when changing or relocating copied material.

## Workflow

1. Read `README.md` and inspect only the files relevant to the requested change. For provenance or source-relationship work, consult `SOURCE.md` and `LICENSE.md`; do not assume details not documented there.
2. Classify the request: Q# syntax/static rules, profile-triage thresholds, repository tests, or benchmark/performance work. Make the smallest change within the stated consumer scope. Do not silently turn a reference snapshot into an executable service, autonomous agent, or upstream integration.
3. For CI/workflow changes, verify that the referenced reusable workflow actually exists upstream and pin it by full commit SHA. Do not invent workflow paths or imply a dependency edge that has not been established.
4. Verify proportionately. For syntax-only requests, use syntax checks and static inspection only; do not imply runtime, simulator, quantum, or hardware validation. The README documents `python -m unittest discover -s tests -v` for its static Q# rule and profile-threshold audit; run it when relevant and report the actual result. Follow README dependency guidance only when the requested test needs those dependencies.
5. For benchmark or performance requests, do not launch expensive or hardware-affecting workloads unless the user explicitly asks. If authorized, use only an existing, relevant, bounded procedure; if none is documented, explain that limitation rather than inventing a benchmark.
6. Report changed paths, checks actually performed and their observed outcomes, plus relevant limitations. Distinguish static checks from runtime execution and avoid claiming behavior that was not tested.

## Scope and claims

Do not claim production readiness, autonomous behavior, real quantum or photonic execution, or external-service availability based on this repository’s documented scope. Do not infer install or runtime behavior from the npm package name. Keep edits focused on the consumer snapshot and its documented tests, provenance, and workflow boundaries.

## Zenith Training and Brainwave Inference Context

- Perform model training locally in the configured Zenith environment. Project Brainwave is an FPGA target for inference with an already-trained model; it is not a training accelerator.
- Keep training, model conversion/compatibility, and inference/deployment as separate stages. Treat Brainwave as a possible inference destination only after training has produced an identified artifact.
- Do not assume a Zenith runner, hardware details, commands, data or artifact paths, resource limits, Brainwave model format, compiler/runtime, endpoint, service, or credentials. Follow only configuration documented in the project or explicitly supplied by the user; identify missing requirements instead of guessing.
- Do not start or resume training, consume compute, incur costs, deploy, or invoke inference unless explicitly requested and the relevant authorized configuration is available. Do not claim target compatibility or successful execution without validation evidence.
- Protect datasets, checkpoints, model artifacts, and credentials; keep them in authorized locations, preserve existing outputs, and respect applicable data/model licenses and approvals.
