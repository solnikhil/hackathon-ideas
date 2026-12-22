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

## Replan on evidence

At each checkpoint compare remaining critical path with time to freeze. Example: with 95 minutes left, a 40-minute release window and a 60-minute run, the run is already too late. Preserve the verified revision. If a test fails, isolate the cause and choose between a bounded retry, simpler method or narrower claim. Cut optional breadth before sacrificing required evidence. Keep a tested fallback independent of fragile live services.

Return a dated schedule with slack, the next concrete action, decision thresholds, and what to drop first. At freeze, hand off exact revision, artifact locations, verified claims, known failures and remaining submission steps. Mark completion only with evidence. If constraints cannot fit, surface the conflict immediately.
