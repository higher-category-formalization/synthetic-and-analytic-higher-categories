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

Use [Hub #4117 · HTT Build Requests & Cache Distribution](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4117) for requests and published links. Keep it outside the claim queue. Do not create another Issue for a retry. Search existing results first. Put one command on the first line of a new comment and the work unit or handoff URL on the next line. Never include credentials or shell commands.

- `/build htt main` requests the latest official Book main.
- `/build htt <full-sha>` uses a lowercase 40-digit Book SHA. Only the current main SHA is eligible for automatic execution.
- `/build htt pr <number>` records a request for maintainer triage. PR code and other revisions stay out of the persistent builder.

The timer stages passing Book builds on Hetzner. With R2 credentials configured, a separate publisher verifies the public archive before updating the commit manifest and latest.json for the toolchain and the Book. Check the publication receipt separately from the build result. With the GitHub App installed, the bot edits one status comment and a reply per request on #4117. It reports cache availability separately from check results. A request never substitutes for a successful result.

## From request to result

1. Workers check existing results and run narrow targets locally. Use the thread for a missing check. Staging groups related PRs under the [lead Issue](staging.md#issue-group-record) and hands one frozen manifest to Integration. Integration requests one final build by full SHA. A request grants no claim, review or merge permission.
2. Resolve main or a PR to a full SHA before running. Record it beside the request permalink. Join identical pending jobs, replace queued obsolete heads and preserve completed reports at their original SHA. The systemd timer polls every 15 minutes. One job runs at a time. General requests join the next scheduled slot. Only a fresh, unedited comment from the configured numeric owner ID can trigger an extra main check. The owner can reuse a successful result less than 12 hours old or use `/build htt main --force` to rerun incremental checks. Check held candidates manually. Never execute comment text. Accept only the listed forms and verified Book objects. Keep untrusted PRs out of the persistent builder until an isolated runner is available.
3. Maintainers report on the same thread and link the result from the work unit or manifest. Reuse a local or remote result only for the checks it actually covered. Distinguish local reports, independent review, final verification and publication. A moved head needs a recheck. Keep detailed environment, root digest, lock, options, owner, attempts and logs with the job rather than copying them across Issues.

```text
Request <permalink> | Book <full SHA> | local / Hetzner | <elapsed>
Root <generated / committed / legacy> | targets <scope and result> | audit <PASS / FAIL / not run>
First failure or log <link> | cache <not published / verified URL and SHA-256>
```

## Hetzner execution

Use the unprivileged `hcfp` account and persistent `/srv/hcfp/htt` checkout for trusted revisions. Start with `LEAN_NUM_THREADS=2`. Keep logs in `/srv/hcfp/logs` and saved artifacts in `/srv/hcfp/artifacts`. Verify a clean source tree before switching. Preserve `.lake` between runs. On first use or a lock change run `lake exe cache get` at the Book revision. Build only the Shared modules pulled in by the Book under its lock.

Local builds need no reservation or approval. For a planned broad build, a short note on the work Issue with the revision and targets helps others avoid duplicate work. Share the result or first failure there. Use #4117 for shared builder requests. Ordinary local checks need no announcement.

Cache use is optional. An older revision can provide a starting point. Check the archive digest and let Lake determine stale targets. Stop Lean and Lake before restoring. The client checks free space and serializes restores in one checkout. It does not lock local builds. If a warm job unexpectedly expands into a broad rebuild, pause and report the first invalidation. Cache reuse never transfers a PASS to another SHA.

Follow the [Book gates](../policies/verification-gates.md#book-builds) on the selected revision. Keep PR checks with a locally generated root separate from verification of the committed integration tree. A warm final check still needs a successful exit.

| First actionable failure | Owner and recovery |
|---|---|
| Missing dependency or stale base | Staging updates the provider and invalidates consumers |
| Deterministic proof or API error | Return the smallest failing target to its owner |
| Suspected resource or I/O failure | Check hashes and memory, retry failed targets once with lower concurrency, then rerun required final gates |
| Upload or checksum mismatch | Publisher holds the release and checks the archived copy |

Group downstream failures under the first failing input, target and diagnostic. Append attempts and logs to that incident. On repeated failure stop automatic retries. Do not open one Issue per downstream error.

The `hcfp-book.timer` service schedule covers 00:00 and 12:00 UTC (09:00 and 21:00 JST). Each new 12-hour slot runs the root check, build and audit even with no new comments or changes. Missed slots coalesce on restart. A polling error does not suppress a scheduled build. Check `/srv/hcfp/queue/state.json`, `result-*.json` and `/var/lib/hcfp-out/reply-*.json` for results, reused requests and triage. A failed check needs investigation before retry.

## Publication

Preserve trusted outputs before cleanup or checkout changes. Bind them to the tested tree and digest. For a candidate wait for the official Book merge and verify tree equality. Record the Hub pin separately so a newer Book main cache is never presented as the mounted revision. Keep the original workspace or equivalent snapshot for the legacy Windows packer.

Plan two publication checks every day, 00:00 and 12:00 UTC (09:00 and 21:00 JST), without waiting for a comment. Resolve official Book main. Reuse an existing verified release or saved successful build before queuing a missing build. Keep the previous working link on failure. The local VM is a fallback.

Keep R2 write credentials outside build processes. Publish the immutable archive, verify anonymous download and SHA-256, then publish the manifest and update the latest links. Record the producer OS, CPU architecture and SHA-256 of lake-manifest.json for diagnostics. Keep one distribution per revision. Missing or different diagnostic fields do not trigger warnings or block reuse. Mark unsigned artifacts explicitly. Retry a failed upload from the saved artifact without rebuilding.
