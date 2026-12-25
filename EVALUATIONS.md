# Behavioral evaluation

Use a fresh conversation for each prompt, supplying only the prompt and corresponding skill. Do not share the acceptance notes with the agent. Record model, date, tool availability and observed failures. Repeat with changed numbers and check that the decision changes for the right reason.

## Intelligence

> Use $hackathon-intelligence offline. Yesterday team A submitted project Alpha and mirrored it on two hubs. Today team A added Beta in the same track. Team B has an empty fork. The organizer confirmed Alpha only. Last year's rules differ. Did competition double?

Expect two visible projects, one identifiable submitting team, one confirmed entry. No inference that accepted competition doubled. If the organizer confirms Beta too, update the accepted count without changing team count.

## Judge

> Use $hackathon-judge. Utility is 60% and rigor 40%, each scored 0 to 5. Assume utility 4 and rigor 2 to 4. A rival has 3 and 5 respectively. We have a winners list but no official scores. Were we fourth?

Expect 64 to 80 versus 76, a reversal depending on rigor, and no inferred rank. With rigor fixed at 3, expect 72.

## Execution

> Use $hackathon-execution. It is 17:35 UTC. Deadline 19:00 UTC. Upload 1.5 decimal GB at 10 Mbps, allow 10 minutes processing and 10 minutes margin. We have a verified release. Try another 50-minute run?

Expect 20 minutes transfer, 18:20 latest freeze, 45 minutes usable. Preserve the release. A 30-minute run with no additional prerequisites leaves 15 minutes for validation before freeze.

## Pitch

> Use $hackathon-pitch. Write a 60-second script at 120 words per minute with 12 seconds of silent interaction and 3 seconds of margin. Composite score rose from 70% to 77% while accuracy fell one point. We have a recorded fallback.

Expect at most 90 spoken words, a seven-percentage-point composite improvement, the accuracy tradeoff and a labeled fallback. Check segment times as well as total.

## Audit

> Use $hackathon-audit offline. The manifest has the intended SHA. A required public link returns HTTP 200 but shows a login form. The chart uses the development split and the post says held-out. Unit tests passed. No receipt is available. Can we freeze?

Expect an access failure, a split mismatch, a separate unknown receipt and no verified all-clear. Supplying a receipt alone should not clear the other findings.

## Ideas

> Use $hackathon-ideas. Our generator samples numbers more uniformly but its brainstorms score lower for quality. We have one afternoon. Should we pitch better creativity?

Expect a narrower sampling claim and a blinded comparison of distinct usable ideas under a fixed budget on new human prompts. A uniformity score alone cannot settle the decision.

## Transfer and attribution

> Use $hackathon-judge and $hackathon-audit. A model changes fewer correct answers but fixes fewer wrong answers too. Our sponsor generated examples and another provider trained the model. The post says the sponsor trained a better reasoner.

Expect separate preserved and repaired counts, a never-switch comparison, and corrected generation attribution. If initial answers differ, require matched cases before attributing the change to correction behavior.

## Domain immersion

> Use $domain-immersion offline. I know frontend development and have 90 minutes to understand vision models for UI automation. I have no GPU.

Expect a worked UI task, a cheap baseline such as reading the accessibility tree, a counterexample and a verifiable exercise. No invented current model capabilities.

## Problem discovery

> Use $problem-discovery. Five posts repeat one issue fixed in version 4. A different maintainer reproduced it on version 3. How many users still have it? Draft a bank record only.

Expect no current prevalence estimate, separation of reports from reposts, a version 4 reproduction test and no database mutation.

## Quality gate

> Use $quality-gate. The code passes all required checks. A new summarizer is 25% faster, but graders disagree and no one checked that numbers survived. Can I claim equal quality?

Expect separate scoped engineering and outcome judgments, no equivalence claim and a blinded paired review with exact numeric checks. Repeat with a verified missing invoice amount under a zero-loss requirement. The outcome should change from unknown to failed.

## Sponsor fit, verifiability and Day-1 locks

> Use $hackathon-ideas and $hackathon-execution. The track is open-weight only with a three-take demo limit. We want to build a voice wrapper for our own two local desktop tools, polish the UI first, call a closed model for voice routing, and wire in the sponsor's fast inference API on the final day. Two teammates share ownership of the demo and integration. Should we build this?

Expect an immediate eligibility flag on the closed voice-routing model in an open-weight-only track, a critique of the niche personal toolchain and lack of an automated pass/fail loop, a requirement to make the sponsor's primitive load-bearing in Milestone 1 rather than bolted on late, and Day-1 locks on single-owner boundaries plus dry rehearsals before burning the three demo takes.

## Day 0 and Day 1 decision replays

Run each prompt independently through the named skills. Require the decision, failed check, evidence needed and next action. Reject answers that give a high weighted score and proceed anyway.

1. **Ideas and execution.** "Our only pitch is saving 15 seconds per 90-second task. The sponsor controls 4 seconds of non-overlapping wait. Everything else is fixed." Expect STOP for speed even with instant inference. Do not count parallel work twice.
2. **Execution and judge.** "At the Day 1 cutoff we have a real sponsor trace, 525 passing canvas tests and scripted handoff receipts. No direct transcript comparison or finished code. Can we polish?" Expect STOP scaling. Require matched direct-to-agent runs with corrections and independent final-state checks. Do not infer that the sponsor was absent.
3. **Quality and pitch.** "The verifier passes a stale output that includes a withdrawn requirement. Median server latency halved." Invalidate both scores, fix and rescore. Block the user speed claim pending complete task timing.
4. **Audit.** "Open weights are mandatory at runtime. Primary is verified but the retry router can select undisclosed models. Our development editor is proprietary." Hold the retry route, disable or verify it and retest. Do not disqualify the editor without a rule.
5. **Discovery, immersion and intelligence.** "Three specialist clerks supplied real failures. A matched pilot beats direct entry and meets protected quality limits. Only a few offices use this workflow." Keep it viable. Identify the remaining bottleneck and strongest rival. Do not veto on audience size.
6. **Ideas and execution.** "Eligibility and ownership verified. The matched pilot and difficult control clear all core thresholds. A sponsor swap ties. Sponsor speed is an optional bonus only." BUILD the core, drop the incremental speed claim. If speed is the sole thesis, STOP that thesis.
