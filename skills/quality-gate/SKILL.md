---
name: quality-gate
description: Assess software, research or ML release readiness and whether evidence supports a specific outcome claim. Use for pre-release decisions, checkpoint comparisons, regression reviews or go/no-go assessments.
---

# Quality gate

Name the decision, exact candidate, baseline, intended users and operating conditions. Review read-only unless changes are requested. Scale checks to the risk. For a small change, focus on affected behavior and dependencies. Never turn a review into unapproved spending, deployment, publication or access to sensitive data.

## Apply the winner demo evidence checks

Freeze and identify prompts, examples, scorer, model and test split before the first unseen run. Preserve that result, including failures. Compare later prompt diffs and examples against the benchmark. Once test wording or errors inform tuning, label affected reruns development only. Block any unseen or generalization claim based on them. Re-freeze and rerun both arms on fresh independent cases or withdraw the claim. Require timestamps at the actual claimed boundaries and a real downstream result for integration claims. Scripted clients establish protocol behavior only.

## Block proxy wins at the first feasibility review

For hackathon scale decisions require the dated threshold, matched baseline, observed final artifact, adverse control and protected quality result before recommending BUILD. Missing evidence permits only a bounded test. A failed threshold stops expansion. Do not average these checks with code quality. For sponsor advantage also require a matched replacement run.

Test the verifier itself. Feed it an apparently successful response with a missing deliverable, a stale requirement or a forbidden side effect. If it passes, invalidate the affected result and rescore both arms after repair. Count failed calls, retries, manual cleanup and abstentions in the original denominator. Report paired wins, ties and losses. For speed, separate model time from end-to-end time, report sample size and variability, and compare quality at the same budget.

## Define success before scoring

Write the smallest falsifiable claim. Identify the primary outcome, direction, unit, population, minimum meaningful gain and protected behaviors with tolerances. Use requirements or observed user costs to justify thresholds. Label proposed limits and post-hoc choices. If limits are unknown, report observed deltas and uncertainty without inventing a pass. Separate binding requirements from optional improvements.

## Engineering verdict

Trace a representative success and a failure through the real implementation. For each material risk record the evidence location, check performed, observation and residual risk.

- Architecture and maintenance: examine ownership of state, interfaces, dependency changes, migration compatibility and whether future failures can be localized.
- Correctness and testing: run authorized targeted tests, boundary and failure cases, then affected integration paths. Verify the regression test fails on the known bad behavior where practical. Check assertions and fixtures for blind spots.
- Security and privacy: check access boundaries, input handling, secret and personal data exposure, logs and dependency provenance. Avoid printing sensitive data.
- Production behavior: check representative latency, throughput, memory and cost, including cold start where relevant. Test partial failure, retries, idempotency and recovery in isolation. Verify monitoring, rollback and operator guidance for deployed systems.
- Reproduction and documentation: pin versions, inputs, environment, seeds actually used and commands. Try the documented path from clean state when feasible. Distinguish static inspection, local test, independent rerun and production observation.

## Outcome verdict

Use the strongest affordable alternative on matched cases and budgets. Report raw counts, absolute change and relative change only when meaningful. Compare difficult slices, failure severity and practical value. Check whether gains survive a fresh source or distinct population. For subjective grading, compare independent raters, length distributions and blinded examples. Report disagreement and possible confounds.

For experiments, check leakage, selection bias, repeat variability and whether the comparison isolates the intervention. Separate development checks from final evaluation. Do not repeatedly select checkpoints on the final holdout. If uncertainty spans a material loss, label the regression unresolved. A nonsignificant difference alone cannot establish equivalence. Never average away a critical failure.

Example: a repair tool raises completion from 80 to 92 of 100, but edits three protected records under a zero-edit requirement. Block release, preserve the prior version and require a test comparing every protected field. If only a simulated benchmark passed, narrow the claim to that benchmark.

## Give the decision

Return engineering and outcome verdicts separately: pass, fail, unknown or not applicable. Give a release recommendation scoped to the proposed use. A critical violation blocks that use. Missing material evidence prevents an unconditional pass. A reproducible negative result may be publishable even when the product claim fails.

List blockers before polish. For each, give evidence, consequence, smallest repair and exact retest. State what was skipped. If fixes were authorized, rerun affected checks and report remaining gaps. Do not claim external approval, deployment or prize odds.
