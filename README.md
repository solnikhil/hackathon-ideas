# Hackathon Ideas

Nine independent agent skills for going from an event brief to a verified submission. Start with the decision you need to make. Each skill works on its own.

| Skill | Example request |
| --- | --- |
| [`$domain-immersion`](skills/domain-immersion/SKILL.md) | Teach me ML through a code review task and show me how to test a baseline. |
| [`$problem-discovery`](skills/problem-discovery/SKILL.md) | Find repeated failures in that workflow and check whether current tools already solve them. |
| [`$hackathon-intelligence`](skills/hackathon-intelligence/SKILL.md) | Compare the last paid places with this year's public entries. Which sponsor opportunity is supported by evidence? |
| [`$hackathon-ideas`](SKILL.md) | I have 30 hours, audio experience and $40. Give me three ideas and a two-hour test that could disprove your favorite. |
| [`$hackathon-execution`](skills/hackathon-execution/SKILL.md) | Our GPU job is delayed. Replan from now until the upload cutoff with one GPU and two builders. |
| [`$hackathon-judge`](skills/hackathon-judge/SKILL.md) | Review this public demo against the attached rubric. What would cost us points even if the code works? |
| [`$hackathon-pitch`](skills/hackathon-pitch/SKILL.md) | Write a 90-second demo with 15 seconds of silent interaction and a fallback if the API fails. |
| [`$hackathon-audit`](skills/hackathon-audit/SKILL.md) | Check the submitted revision against the rules. Separate verified passes, blockers and missing evidence. |
| [`$quality-gate`](skills/quality-gate/SKILL.md) | Is this release safe to ship, and which outcome claims can we defend? |

## Install all nine

For Codex with recursive skill discovery, clone once. All nine skills live in this checkout.

**Windows PowerShell**

```powershell
git clone https://github.com/solnikhil/hackathon-ideas.git "$HOME/.agents/skills/hackathon-ideas"
```

**macOS or Linux**

```sh
git clone https://github.com/solnikhil/hackathon-ideas.git ~/.agents/skills/hackathon-ideas
```

Start a fresh session. To update, run `git pull --ff-only` inside the checkout. If you ran the original installer, run `python install.py` there to list possible duplicate sibling folders. Compare those with the corresponding folders under `skills/`, preserve any edits and move obsolete copies outside the discovery tree.

For clients requiring a flat directory, clone outside the discovery tree and run `python install.py --dest PATH_TO_SKILLS` with Python 3.9+. This exports all nine skills, skips identical files and refuses to overwrite differing copies. To install one skill, copy its SKILL.md and agents directory only.

## Using the toolkit

Provide the event rules, team constraints and current artifacts. For a second opinion, start a fresh session with the judge skill and give it only what judges can access. Compare the review with your internal evidence afterward. Pass the resulting prioritized fixes to execution, then verify the exact release with audit.

These are instructions for an agent. Live research, command execution and anonymous checks depend on its tools and permissions. Treat estimates as estimates. Neither a competitor scan nor a mock review establishes your actual rank.

See [evaluation scenarios](EVALUATIONS.md) for examples of how to test the skills on a new agent, and [post-mortems](postmortems/README.md) for logged event retrospectives and durable rules folded back into the skills.
