# Hackathon Ideas

Six independent agent skills for going from an event brief to a verified submission. Start with the decision you need to make. Each skill works on its own.

| Skill | Example request |
| --- | --- |
| [`$hackathon-intelligence`](skills/hackathon-intelligence/SKILL.md) | Compare the last paid places with this year's public entries. Which sponsor opportunity is supported by evidence? |
| [`$hackathon-ideas`](SKILL.md) | I have 30 hours, audio experience and $40. Give me three ideas and a two-hour test that could disprove your favorite. |
| [`$hackathon-execution`](skills/hackathon-execution/SKILL.md) | Our GPU job is delayed. Replan from now until the upload cutoff with one GPU and two builders. |
| [`$hackathon-judge`](skills/hackathon-judge/SKILL.md) | Review this public demo against the attached rubric. What would cost us points even if the code works? |
| [`$hackathon-pitch`](skills/hackathon-pitch/SKILL.md) | Write a 90-second demo with 15 seconds of silent interaction and a fallback if the API fails. |
| [`$hackathon-audit`](skills/hackathon-audit/SKILL.md) | Check the submitted revision against the rules. Separate verified passes, blockers and missing evidence. |

## Install all six

Clone the original skill into your personal skills directory. The included Python 3.9+ installer copies the other five into sibling folders. It skips identical copies and stops before replacing a different local version. No packages or API keys are required for installation.

### Windows PowerShell

```powershell
git clone https://github.com/solnikhil/hackathon-ideas.git "$HOME/.agents/skills/hackathon-ideas"
python "$HOME/.agents/skills/hackathon-ideas/install.py"
```

### macOS or Linux

```sh
git clone https://github.com/solnikhil/hackathon-ideas.git ~/.agents/skills/hackathon-ideas
python3 ~/.agents/skills/hackathon-ideas/install.py
```

**Already cloned the original skill?** Run `git pull --ff-only` in that checkout instead of cloning again, then run the Python command above. Start a fresh agent session. To install only one skill, copy its folder from [skills](skills) into your client's skills directory. The original ideas skill remains at the repository root.

## Using the toolkit

Provide the event rules, team constraints and current artifacts. For a second opinion, start a fresh session with the judge skill and give it only what judges can access. Compare the review with your internal evidence afterward. Pass the resulting prioritized fixes to execution, then verify the exact release with audit.

These are instructions for an agent. Live research, command execution and anonymous checks depend on its tools and permissions. Treat estimates as estimates. Neither a competitor scan nor a mock review establishes your actual rank.

See [evaluation scenarios](EVALUATIONS.md) for examples of how to test the skills on a new agent.
