# Contributing to TechSense

Start with a case where an agent made the wrong decision. Describe the request, the observed result and a check that distinguishes a real fix from a plausible mistake. Use synthetic data.

- Keep general routing in [SKILL.md](skills/techsense/SKILL.md) and task-specific guidance in [references](skills/techsense/references).
- For a script change, add an executable regression test. Keep helpers usable without third-party packages.
- For an instruction change, compare the same task with and without the change. Include the model, runtime, limitations and a nearby case that should stay unchanged.
- For setup changes, update the five README files.

## Local checks

Use Python 3.11+ and Git from the repository root.

```sh
python skills/techsense/evals/test_scope.py -v
python -m unittest discover -s tests -v
python tools/build.py
```

The build produces two archives and SHA256SUMS.txt under dist/. To prepare a release update the skill heading, plugin manifests, download links and changelog together.

## Pull requests

Explain the failure, show what changed and report the checks you ran. Remove secrets and local paths from examples. Contributions use the [MIT license](LICENSE).
