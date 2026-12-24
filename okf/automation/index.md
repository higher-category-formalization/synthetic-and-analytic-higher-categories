---
type: index
title: Automation task directory
description: Choose an action and read the relevant procedure.
status: active
tags: [automation, routing]
updated: "2026-12-24"
---

# Automation task directory

Start with [AGENTS.md](../../AGENTS.md), the current goals and the matching [policy](policies/scope.md). Pick one row. Use one plain-text prompt from `prompts/` for an ordinary assignment or one file from `dot/` for a scheduled run. Read its procedure and the linked checks that apply. A role name supplies no additional permissions.

## Ordinary agents

| Assignment | Entry | Required result and reason |
|---|---|---|
| Choose work | [Assignments and claims](workflows/parallel-workflow.md#choosing-the-next-assignment) | Check live ownership to avoid duplicating an active effort. |
| Implement §1 | [Worker](prompts/worker.txt) · [procedure](workflows/work.md) · [claims](workflows/parallel-workflow.md#github-claims) · [gates](policies/verification-gates.md) | One outcome, verified head and missing premises. Reuse shared providers. |
| Review §4 | [Independent reviewer](prompts/reviewer.txt) · [procedure](workflows/adversarial-review.md) | Two judgments on one head so a successful build cannot mask a source mismatch. |
| Stage §5 | [Staging](prompts/staging.txt) · [procedure](workflows/staging.md) | Freeze reviewed heads and list exclusions to prevent drift. |
| Merge and mount §5 | [Integration](prompts/integration.txt) · [procedure](workflows/integration.md) · [reconciliation](workflows/integration.md#reconciling-open-work-units) | Verify the tree and remote pin before closing any unit. |
| Human request §6 | [Intake](prompts/intake.txt) · [procedure](workflows/issue-planning.md) | Reuse an Issue or propose one bounded outcome. |
| Literature §7 | [On-demand discovery](prompts/literature.txt) · [procedure](workflows/issue-planning.md) | Propose a new research direction without starting it. |
| Request a Book build or publish | [Shared thread](workflows/builds.md#one-shared-book-thread) · [results](workflows/builds.md#from-request-to-result) | One request per revision, one incident per cause. Link results back to the owning Issue. |
| Revisit mathematics | [Evidence](policies/evidence.md) | Preserve dated findings and trace affected consumers. |

The numbers map the earlier catalog to its current owners. The old §5 handoff now has two separate assignments. For specialist planning use [issue planning](workflows/issue-planning.md).

**Stopping rule.** Single assignments stop at the agreed handoff. Only explicit continuous participation returns to [selection](workflows/parallel-workflow.md#choosing-the-next-assignment) after recording evidence and releasing ownership. Refresh remote goals, requests, pauses and leases. Retain the user's fixed scope and parameters. Never inherit review independence or a maintainer reservation from a previous role.

## Scheduled Dot jobs

Select only the configured job. Never chain scheduled jobs. Keep existing permissions and apply the [planning rules](workflows/issue-planning.md) before creating Issues. These entries never join the ordinary work queue. The existing schedule controls execution.

| Job | Purpose and write boundary |
|---|---|
| [§8 Planner](dot/planner.txt) | Reconcile actual mathematical gaps with existing Issues. Stop at handoff, even if nothing is filed. |
| [§10 Activity](dot/activity.txt) | Attribute recent contributions. Update only the README activity markers after complete collection. |
| [§11 Progress](dot/progress.txt) | Verify pinned mathematical progress and queues. Preserve incomplete views and the activity table. |
| [§12 Reuse scout](dot/reuse-scout.txt) | Report reusable external results against specific needs. Never change dependencies or mark reports ready. |

The [initial cycle](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/32b7a65834a7fb7f523880a8aa4676884a4b397d/okf/automation/initial-cycle-2026-12-10.md) is historical.
