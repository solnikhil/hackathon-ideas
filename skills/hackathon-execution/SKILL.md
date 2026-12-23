---
name: hackathon-execution
description: Plan or replan hackathon delivery under a deadline, compute budget and team constraints. Use for critical paths, experiment checkpoints, scope cuts, recovery and handoff to submission.
---

# Hackathon Execution

Turn the chosen idea into a schedule the actual team can deliver. If asked to implement, execute authorized work, verify outcomes and replan from observed results. A planning request alone grants no permission to spend credits, provision resources, publish or submit.

## Work backward

Verify the official cutoff, timezone, daylight saving, separate registration or video deadlines and whether upload completion or submission receipt counts. Show event and local times with dates. Resolve ambiguous times before relying on them. Compute remaining wall time and each person's available hours separately. If late, check official extensions and preserve receipts. Do not imply a late edit will count.

List required artifacts and dependencies. Estimate realistic and delayed durations using prior runs or a timed sample. Reserve time for queueing, cold starts, retries, file transfer, processing, anonymous checks and receipt. For uploads use bytes times eight divided by measured bits per second, plus processing and margin. Derive a freeze time from these costs. Never put two simultaneous tasks on one person or exclusive GPU. Parallel work only saves elapsed time when dependencies and capacity permit.

## Prove the risky part first

Define the user task, baseline, meaningful improvement, regression limit and smallest end-to-end run that can invalidate the approach. Give each milestone an owner, latest start, duration, dependency, output and acceptance test. Distinguish an early feasibility run from the deliverable. Keep production requirements such as error handling and reproducibility in scope where essential to the use case.

For paid runs estimate total cost across failed attempts, storage and idle time. Record price assumptions, approved cap and stop rule. Bound retries by both remaining money and time. Save revision, environment, inputs, actual seeds, commands, logs and outputs for each material result. Keep credentials and private data out of artifacts.

## Schedule a decision before scaling

Before the largest training run or integration, run the simplest credible workaround on the same inputs. Check headroom, then show a complete user task with a visible failure and a verifiable outcome. Estimate how many more correct completions, saved minutes or newly feasible workloads would justify the cost. Put the proceed, narrow or stop decision on the calendar while a pivot is still possible.

Keep development examples separate from an untouched challenge set. Split by the source of likely leakage, such as author, repository, template family or recording session. For synthetic training, budget for consented real inputs or an independently constructed test. Record which examples informed design changes. If the final set is reused for tuning, label it development evidence and reserve a fresh check. Capture the sponsor step and a fallback during the run.

## Check outcome quality

Run a fixed development regression suite at each serious checkpoint. Track task gain, cost and quality by slice, including output length and grader disagreement where relevant. Keep a last known good revision. Use $quality-gate before scaling and reserve fresh data for final verification.

## Replan on evidence

At each checkpoint compare remaining critical path with time to freeze. Example: with 95 minutes left, a 40-minute release window and a 60-minute run, the run is already too late. Preserve the verified revision. If a test fails, isolate the cause and choose between a bounded retry, simpler method or narrower claim. Cut optional breadth before sacrificing required evidence. Keep a tested fallback independent of fragile live services.

Return a dated schedule with slack, the next concrete action, decision thresholds, and what to drop first. At freeze, hand off exact revision, artifact locations, verified claims, known failures and remaining submission steps. Mark completion only with evidence. If constraints cannot fit, surface the conflict immediately.
