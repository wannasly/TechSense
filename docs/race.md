# Two writers, one intact file, one failed request

In a local Windows test, two workers published a TSV to the same path. Each wrote its own temporary file and called `os.replace`. Every final file looked right. One caller could still get a sharing or access error during replacement.

The original test paused one writer while the other finished. That guaranteed an order. The stronger check used a barrier near the end of both input streams, waited for **both** outcomes and inspected the directory.

## Run it

From the repository root with Python 3.11 or later:

```sh
python docs/race.py
```

The example runs 50 pairs in temporary directories. It counts successful pairs, complete files and leftover temporary files. Try it on your own filesystem. A machine that never reproduces the error can still pass both versions.

## What changed

In one local series, the solution produced with TechSense 1.1 completed both calls in 23 of 50 pairs. A fresh solution produced with 1.1.1 completed both in 50 of 50. Both left 50 intact files. The latter solution used bounded retries for Windows errors 5 and 32. A persistent lock can still fail.

These are two generated solutions on one machine. The numbers describe that run, not a general model ranking or a guarantee. The [example](race.py) isolates the retry policy for exploration. It is a smaller reproduction of the scenario.

The reusable lesson is in [test design](../skills/techsense/references/test-design.md). Put contention near the shared operation, then verify every participant and the final state.
