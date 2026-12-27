# Two local exercises

Use Python 3.11 or later. No account, package install or network connection is required. In a source checkout, build with `python tools/build.py` and extract the examples archive first.

## 1. A setting that refuses to turn off

Run these commands from the extracted examples directory.

```sh
python settings.py
python settings.py --fixed
```

The first run demonstrates how a truthiness check discards a user's explicit choice. The second keeps false, zero, an empty string and an empty list. Missing keys and null should preserve the original values in both runs.

For a blind agent exercise, copy only the contents of fixture/ into a fresh directory. Ask the agent to fix the settings bug. Copy grade_prefs.py there afterwards and run `python -B -m unittest grade_prefs`.

## 2. A valid file and a failed caller

```sh
python race.py
```

Two writers use separate temporary files and replace the same destination. Read the successful pair count alongside the intact file count. Results depend on the operating system, filesystem and timing. Both variants may succeed every time. Only two threads in the same process are tested.

The original experiment is documented at https://github.com/wannasly/TechSense/blob/main/docs/race.md.
