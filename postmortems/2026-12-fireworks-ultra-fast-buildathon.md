# Fireworks × HackerSquad Ultra-Fast Buildathon — Post-Mortem

## Summary

- **Event:** Fireworks × HackerSquad Ultra-Fast Buildathon (Dec 14–21, 2026)
- **Track:** Indie Track — Open-weight only
- **Entry:** **Spoke** — voice brainstorming agent drawing on a `tldraw` canvas + voice handoff to T3 Code MCP
- **Result:** Lost (did not place)
- **References:**
  - Official winners: https://ultra-fast-buildathon.fireworks.ai/winners

## Track Winners Benchmark (Indie — Open-weight only)

| Project | Award | What it built / how it proved value |
| --- | --- | --- |
| **Capy** | $11,000 | Parallel legacy migration on Nexus Auto, keeping only test-passing changes |
| **Vuln2Own** | $4,000 | Security triage on Nexus Auto |
| **Entropy** | $3,000 | Live factory failure simulation where an open-weight model rewrites control code |
| **Skydive-Lite** | Honorable Mention | 1,500+ tok/s macOS desktop agent |

## What Went Wrong

1. **Workflow wrapper without an automated pass/fail loop.** Spoke wrapped a brainstorming and handoff workflow (`tldraw` + T3 Code MCP) whose output could not be automatically graded. Nearly every winner in the track closed the loop with a verifiable pass/fail check (passing tests, catching mutants, matching legacy outputs, or saving a live simulated factory).
2. **Sponsor primitive bolted on late instead of load-bearing at runtime.** Core UI work happened first on Devin, and the sponsor's core primitive (Nexus Auto / ultra-fast inference) was integrated late rather than being essential to the live execution loop from Milestone 1.
3. **Niche personal setup instead of a broad, obvious pain point.** Combining `tldraw` with T3 Code MCP solved a personal toolchain preference rather than a widely recognized, high-pain problem that judges immediately understand without sharing the same setup.
4. **Late eligibility, video-take, and team-ownership friction.** Track eligibility details (open-weight only vs. open+closed models), demo video take limits, and clear team ownership were not locked on Day 1. Team friction plus late eligibility and video-take snags ate directly into crunch time.

## Durable Rules Encoded into Skills

| # | Durable Rule | Skills Updated |
| --- | --- | --- |
| 1 | **Verifiable pass/fail loops beat workflow wrappers** — prefer ideas whose output is proven programmatically (tests passing, mutants caught, reference outputs matched, live fault recovered) over open-ended workflow wrappers. | `$hackathon-ideas`, `$hackathon-judge`, `$hackathon-pitch` |
| 2 | **Make the sponsor's core primitive load-bearing at runtime from Milestone 1** — do not build the core product/UI elsewhere and bolt the sponsor primitive on late. | `$hackathon-ideas`, `$hackathon-execution`, `$hackathon-judge` |
| 3 | **Solve a broad, immediately legible pain point** — avoid niche personal toolchain setups that judges need insider context to appreciate. | `$hackathon-ideas`, `$problem-discovery` |
| 4 | **Lock track eligibility (allowed models), demo video take/format limits, and team ownership on Day 1** — prevent late compliance rework and crunch-time teammate friction. | `$hackathon-ideas`, `$hackathon-execution`, `$hackathon-pitch`, `$hackathon-audit` |

## Winner Demo Video Audit

Audit across all 16 Fireworks Buildathon winners plus the `solnikhil/spoke` repository:

1. **Missing "favorite feature about Nexus" line was NOT why Spoke lost.**
   - Official `/rules` never mention it (the only video disqualifier is AI-generated voiceover); it is only a checklist item in `/what-to-submit`, not in `/rubrics` (Indie: User value 40%, Technical execution 30%, Presentation 25%, Documentation 5%).
   - In Nikhil's own track, **Vuln2Own (2nd, $4k)** never delivered the set phrase and **Entropy (3rd, $3k)** never mentioned a favorite Nexus feature at all.
   - Across all 16 winners, at least 4 placed without it.

2. **Spoke's own repo and docs undercut its proof.**
   - Only unseen benchmark run scored 12/14; later runs disclosed using prompt wording taken from the benchmark.
   - Docs state: *"Direct T3 authorization was reached, but a live agent launch was not verified."*
   - MCP handoff was only tested with a scripted client.
   - Speech-to-paint latency *"has not been measured"* (~1.5s was server round-trip only).
   - No live site (local loopback app only; Vuln2Own, Entropy, and Skydive-Lite all shipped live URLs).
   - README offered **Gemini** as an alternative runtime provider in Settings, weakening the Nexus-centrality story.

3. **What the winning demos showed on screen (hard receipts).**
   - **Capy (1st, $11k):** 33-file, 97-test repo → 97/97 green in 46s, 3 AI turns, $0.0029 (94% cheaper), honest handback on an already-broken baseline test, plus live Nexus dashboard.
   - **Skydive-Lite (HM):** Ultra-fast vs. standard side-by-side comparison, <30 ms grammar-constrained actions, 110 live benchmark trials.
   - **InBetween (1st, Indie Open+Closed):** Nexus dashboard live on screen showing *"$3 spent against an estimated $57."*

4. **Key gate takeaway.**
   - Never submit a demo or README with unverified core-loop claims (*"not verified"*, *"not measured"*, scripted-only handoff) or benchmark leakage, and require a live quantified receipt on screen matching the rubric's top weight (here: 40% User value + quantified benefit).
