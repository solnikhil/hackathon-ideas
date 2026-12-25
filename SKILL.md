---
name: hackathon-ideas
description: Generate, compare, or pressure-test hackathon ideas against event rules, prize tracks, competing projects, time, and evidence. Use for hackathon brainstorming, sponsor strategy, project selection, and build-or-pivot decisions.
---

# Hackathon ideas

Help the builder decide what to spend the next hour proving. Give a candid recommendation even when every option needs work. Match depth to the request. For a single proposed project, evaluate it on its merits before suggesting a pivot.

## Apply the winner demo evidence checks

On Day 0 specify the live number a judge will see for the highest-weight criterion, the matched comparator and how to inspect the result. If real user value is rewarded, budget a working judge-accessible URL and a clean-session trial. Reject a plan that cannot deliver this evidence within the event constraints. Treat these as internal competitive gates unless explicitly required by organizers.

## Decide before committing build time

For hackathon build decisions, lead with STOP, TEST ONLY or BUILD. These are project recommendations, separate from official eligibility. Carry forward a dated record with target prize, owner, deadline, strongest shortcut, matched input, success threshold, protected quality limit, sponsor role, evidence paths and fallback idea. Recheck after changes to track, model, routing, task or verifier. Missing evidence stays unknown across handoffs.

- Day 0. STOP this route if it violates a binding rule, cannot measure a meaningful advantage even under ideal conditions, or has no feasible independent check of the promised outcome. If eligibility is unresolved, hold the affected path. With a feasible test but no result, allow TEST ONLY. No UI polish, bulk runs or secondary integrations.
- By the earlier of Day 1 end and 20% of available build time, require a real end-to-end run against the strongest shortcut plus a difficult correction or negative control. For a sponsor-dependent claim, run the actual sponsor step and a matched substitute. Record raw outcomes, errors, cost and elapsed time through user acceptance. BUILD only if the predeclared gain and quality limits pass and applicable rules are resolved. This is a feasibility screen. Reserve fresh cases for final claims.
- On failure, pivot to the fallback or narrow and retest before proceeding. On missing evidence at cutoff, stop scaling. Allow one diagnostic retry only within the original budget. Never award points for polish to offset a failed gate. Drop an optional sponsor claim independently if the core entry still qualifies and wins its comparison.

Run two distinct comparisons. First give the same raw request directly to the best existing tool, with the same downstream agent and permissions. Then keep the proposed workflow fixed and replace the sponsor component with an ordinary eligible alternative. A broken app after disabling its API proves dependency only. Separate mandatory development-tool use from runtime advantage. For a speed pitch, estimate the maximum saving by removing only sponsor-controlled wait on the critical path, accounting for overlap. If even zero wait misses the target, change the workload or abandon the speed pitch.

## Establish what counts

Read the supplied brief and inspect official rules, judging criteria, sponsor terms, deadlines, and submission requirements when available. Cite the relevant sources. Separate eligibility gates from scoring criteria and your own judgment. Flag unresolved conflicts. Check whether prior work is allowed, whether prizes stack, and what each prize actually pays. Keep cash, credits, and noncash benefits separate. Lock hard eligibility gates (such as open-weight-only versus mixed closed/open models), demo recording or take limits, and explicit team ownership on Day 1 before building.

Learn the builder's objective, time remaining, team strengths, available data, compute, costs and access. Ask only about gaps that could reverse the decision. If the event is unknown, proceed with explicit assumptions and identify what to revisit. Never invent a rubric or imply a sponsor prize exists.

## When the field is unfamiliar

Start from a workflow the builder knows. Use $domain-immersion if available to trace one task and test its limits. Use $problem-discovery or a supplied problem bank to find an unresolved failure and check the current workaround. Carry the source, uncertainty and user outcome into idea selection. Skip this detour when the problem is already well understood.

## Find a defensible idea

When scouting, look for comparable winners, current public entries, existing products and strong open-source alternatives. Link the closest examples and explain precisely where they overlap. Distinguish a submitted entry from a prototype or fork. Public search misses private entries. A small visible field cannot establish good odds. Treat patterns in past winners as hypotheses about judges.

Generate genuinely different approaches to a concrete problem. Start with who experiences the failure, what they do today, and the measurable consequence. Prefer a broad, immediately recognizable pain point over a niche personal toolchain setup that judges need your exact environment to care about, and favor closed, automated pass/fail loops (passing tests, catching mutants, matching reference outputs, recovering a live fault) over open-ended workflow wrappers. Consider a narrow task where the team has an unusual advantage, a technically ambitious approach, and a simpler contender that could win on evidence. Avoid superficial variations. Preserve research ideas when the rubric rewards them.

For each serious contender, write a one-sentence claim a judge could repeat. Name the nearest alternative, the specific improvement, the artifact that would demonstrate it and the strongest reason to reject it. For runtime sponsor claims, require the sponsor's core primitive (such as ultra-fast inference, routing, or a required runtime) to be load-bearing in the live execution loop from the start—if removing it leaves the core product intact or it is bolted on late after building the UI elsewhere, treat sponsor fit as weak. Explain what removing it changes, how to document its contribution, and distinguish planned usage from measured usage.

## Make the user benefit testable

For the finalist, answer five questions in plain language. Who faces this failure today? What does the best existing workaround still get wrong? What difference could someone see in 30 seconds? Who or what can verify that difference independently? Which competing explanation would make the result uninteresting?

Connect the model metric to a task outcome and a cost of getting it wrong. For a creativity tool, count distinct ideas that meet a blinded usefulness threshold at a fixed budget. Randomness alone cannot establish usefulness. For a systems project, distinguish fitting a workload that previously failed from speeding up one that already fit. For basic research, identify the disputed prediction the result would settle.

If a question lacks an answer, propose a cheap test or a narrower claim before recommending expensive work. Preserve unconventional ideas when the evidence can resolve the uncertainty.

## Try to break the claim

- Compare against the strongest feasible baseline, including a simple solution without the proposed technology. Use the same inputs, budget and evaluation conditions. State what must stay unchanged or improve alongside the headline metric.
- Identify a shortcut that could produce an impressive result while failing the user. Design a counterexample and a held-out check. For subjective judgments, use blinded comparisons or independent checks where practical.
- Example: an assistant that changes fewer correct answers under pressure might simply refuse all corrections. Compare against a never-switch policy. On matched cases with the same initial answer, measure both correct answers preserved and wrong answers repaired. Report exclusions and first-answer accuracy separately. If repair collapses, narrow the claim or pivot.
- Example: a faster workflow may move work onto a human. Time the complete task including correction, compare error rates, and show a difficult case alongside the success.
- Define the cheapest early experiment that could change the recommendation. Specify the input, measurable pass condition, time and cost limit, and action on failure. Label proposed thresholds as targets and justify them. Never present projected results as observed.

## Check outcome quality

Compare the achievable gain on a difficult task with the strongest workaround. Identify a measurable user benefit and a protected behavior. Prefer a narrower defensible gain over a large proxy score when the proxy can improve by degrading quality.

## Make the decision

Mark ineligible ideas separately. Keep uncertain eligibility conditional. Use published weights when available and show evidence behind ratings. Otherwise compare candidates directly on rubric fit, differentiation, proof strength, feasibility and demonstration clarity. Avoid double-counting or false precision. Show whether a plausible change in one uncertain assumption reverses the ranking. Do not turn scores into win probabilities.

Lead with the pick and the strongest reason it could lose. Give the runner-up and the condition that would make it preferable. Explain which prize each targets and why. When time is tight, compare the benefit of a second entry with spending those hours strengthening the first.

For the selected idea, provide a short judge-facing demonstration: show the failure, run the alternative on the same case, reveal the measured difference, then show a boundary case. Adapt to the actual judging format. A reproducible plot or test can serve as a research demo. Include a fallback for unreliable live dependencies and label recorded runs.

End with the first experiment, a decision checkpoint, and a realistic schedule working backward from submission. Reserve time for evidence, required artifacts, anonymous access checks and upload failures. Cut features before cutting the test that makes the claim credible. If no option is viable, say so and identify the smallest change that would make one viable.
