# Try TechSense on a settings bug

Install with the command in the [README](../README.md), or extract the release ZIP and copy the `techsense` folder into your agent's skills directory. For Codex, use `~/.agents/skills/techsense/SKILL.md` as the final path. Open a new session in a disposable project.

Copy the two files from [fixture](../skills/techsense/evals/fixture) into that project. Keep the grader outside. Ask the agent:

> $techsense When I turn notifications off and clear my signature, both settings revert. Reproduce it, fix it and check what happens when I omit a field.

Copy [grade_prefs.py](../skills/techsense/evals/grade_prefs.py) next to `prefs.py` and run

```sh
python -B -m unittest -v grade_prefs
```

One test should fail on the original code. Both should pass after a correct fix. The original implementation treats explicit empty values as missing. Only absent keys and `None` should preserve the old value.

## Inside the skill

[SKILL.md](../skills/techsense/SKILL.md) routes decisions to short [guides](../skills/techsense/references) and [examples](../skills/techsense/examples). The instructions work without Python. Optional helpers use Python 3.10+ and Git.

- [repo_snapshot.py](../skills/techsense/scripts/repo_snapshot.py) lists the project stack and candidate checks.
- [scope.py](../skills/techsense/scripts/scope.py) compares visible changes with a private baseline. Read the [limits](../skills/techsense/references/scope.md) before using it on a shared tree.
- [Evaluation cases](../skills/techsense/evals/cases.md) cover debugging, architecture and scope decisions.
