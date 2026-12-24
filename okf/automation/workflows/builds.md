---
type: reference
title: Builds and distribution
description: Reuse verified outputs and consolidate failure reports.
status: active
tags: [automation, builds]
updated: "2026-12-24"
---

# Builds and distribution

## One shared Book thread

Use one long-lived Hub Issue titled **HTT Build Requests & Cache Distribution**. Search open and closed Issues first. A maintainer creates or reopens it once, pins it and replaces the setup links here and in the work unit template with its URL. Keep it outside the claim queue, without work-unit, lane or ready labels. While the thread is absent, report local results on the work unit or lead Issue. The Hetzner checkout has been tested manually. Polling, scheduled publication and replies are planned, not enabled by these instructions.

Copy this opening post when commissioning the thread. Add the latest successful download link and update the service state when available.

> **Service state** — Manual. A comment records a request. Wait for a result before relying on a build.
>
> **Latest published cache** — Pending. Include the actual Book SHA, Lean version, platform, archive URL and SHA-256 here after publication.
>
> Search for an existing request or result first. Comment once per new revision. Use one of the forms below, replacing placeholders. Add the work unit or lead Issue link on the next line. Never paste commands, keys or credentials.
>
> - `/build htt main` — current official Book main
> - `/build htt pr <number>` — Book PR check, subject to maintainer triage
> - `/build htt <full-sha>` — exact Book revision, including a frozen integration candidate
>
> Local reports are welcome. Include the full Book SHA, targets, outcome, elapsed time and first error or log link. Link the result back to the originating Issue. Leave discussion of the proof on that Issue.

## From request to result

1. Workers check existing results and run narrow targets locally. Use the thread for a missing check. Staging groups related PRs under the [lead Issue](staging.md#issue-group-record) and hands one frozen manifest to Integration. Integration requests one final build by full SHA. A request grants no claim, review or merge permission.
2. Resolve main or a PR to a full SHA before running. Record it beside the request permalink. Join identical pending jobs, replace queued obsolete heads and preserve completed reports at their original SHA. Once enabled, poll every 15 minutes. Run one job at a time, prioritizing frozen candidates. Never execute comment text. Accept only the listed forms and verified Book objects. Keep untrusted PRs out of the persistent builder until an isolated runner is available.
3. Reply on the same thread and link the result from the work unit or manifest. Reuse a local or remote result only for the checks it actually covered. Distinguish local reports, independent review, final verification and publication. A moved head needs a recheck. Keep detailed environment, root digest, lock, options, owner, attempts and logs with the job rather than copying them across Issues.

```text
Request <permalink> | Book <full SHA> | local / Hetzner | <elapsed>
Root <generated / committed / legacy> | targets <scope and result> | audit <PASS / FAIL / not run>
First failure or log <link> | cache <not published / verified URL and SHA-256>
```

## Hetzner execution

Use the unprivileged `hcfp` account and persistent `/srv/hcfp/htt` checkout for trusted revisions. Start with `LEAN_NUM_THREADS=2`. Keep logs in `/srv/hcfp/logs` and saved artifacts in `/srv/hcfp/artifacts`. Verify a clean source tree before switching. Preserve `.lake` between runs. On first use or a lock change run `lake exe cache get` at the Book revision. Build only the Shared modules pulled in by the Book under its lock.

Use a compatible published cache as a starting point, even from an older revision. Check the archive digest and let Lake determine stale targets. If a warm job unexpectedly expands into a broad rebuild, pause and report the first invalidation. Cache reuse never transfers a PASS to another SHA.

Follow the [Book gates](../policies/verification-gates.md#book-builds) on the selected revision. Keep PR checks with a locally generated root separate from verification of the committed integration tree. A warm final check still needs a successful exit.

| First actionable failure | Owner and recovery |
|---|---|
| Missing dependency or stale base | Staging updates the provider and invalidates consumers |
| Deterministic proof or API error | Return the smallest failing target to its owner |
| Suspected resource or I/O failure | Check hashes and memory, retry failed targets once with lower concurrency, then rerun required final gates |
| Upload or checksum mismatch | Publisher holds the release and checks the archived copy |

Group downstream failures under the first failing input, target and diagnostic. Append attempts and logs to that incident. On repeated failure stop automatic retries. Do not open one Issue per downstream error.

## Publication

Preserve trusted outputs before cleanup or checkout changes. Bind them to the tested tree and digest. For a candidate wait for the official Book merge and verify tree equality. Record the Hub pin separately so a newer Book main cache is never presented as the mounted revision. Keep the original workspace or equivalent snapshot for the legacy Windows packer.

Plan two publication checks every day, 00:00 and 12:00 UTC (09:00 and 21:00 JST), without waiting for a comment. Resolve official Book main. Reuse an existing verified release or saved successful build before queuing a missing build. Keep the previous working link on failure. The local VM is a fallback.

Keep R2 write credentials outside build processes. Publish immutable platform-specific files, manifest last. Verify anonymous download and SHA-256 before updating the opening post. Mark unsigned artifacts explicitly. Retry a failed upload from the saved artifact without rebuilding.
