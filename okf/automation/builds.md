---
type: reference
title: Builds and distribution
description: Reuse verified outputs and consolidate failure reports.
status: active
tags: [automation, builds]
updated: "2026-12-24"
---

# Builds and distribution

Record repository, full commit and tree, toolchain, manifest digest, platform, options, target set, purpose, owner, expiry, state and log. Compare the full input set before dispatch. Attach to an existing running job or reuse trusted equivalent evidence. Keep independent checks and clean builds distinct. Coalesce queued revisions and mark old results superseded.

For HTT use targeted Lake builds during development. Integration runs `lake --wfail build` and `lake env lean tests/AxiomAudit.lean` plus applicable Book gates. A warm final check still needs a successful exit.

| First actionable failure | Owner and recovery |
|---|---|
| Missing dependency or stale base | Staging updates the provider and invalidates consumers |
| Deterministic proof or API error | Return the smallest failing target to its owner |
| Suspected resource or I/O failure | Check hashes and memory, retry failed targets once with lower concurrency, then rerun required final gates |
| Upload or checksum mismatch | Publisher holds the release and checks the archived copy |

Group downstream failures under the first failing input, target and diagnostic. Append attempts and logs to that incident. On repeated failure stop automatic retries. Do not open one Issue per downstream error.

Snapshot only approved outputs from a trusted integration workspace. Bind evidence and digest to the tested tree before cleanup. After verifying the Hub pin, package against that pin, compare tree and environment, upload immutable files and publish the manifest last. Verify an anonymous download and SHA-256. Label unsigned artifacts explicitly. Keep write credentials outside contributor and VM processes. The current Windows packer needs the original workspace until packaging or an equivalent preserved copy.

Every 12 hours check for a missing release. Reuse a saved artifact first. Only schedule a VM build for an uncovered eligible revision, under a separate platform key. This cadence is a proposal and does not install a timer.
