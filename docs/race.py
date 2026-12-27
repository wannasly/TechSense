"""Local reproduction of competing file replacements. Python 3.11+."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
import os
import time


def attempt(retry):
    with TemporaryDirectory() as folder:
        target = Path(folder) / "orders.tsv"
        ready = Barrier(2, timeout=5)
        versions = [f"id\tname\n{i}\tbatch-{i}\n".encode() for i in range(2)]

        def publish(i):
            tmp = target.with_suffix(f".{i}.tmp")
            try:
                tmp.write_bytes(versions[i])
                ready.wait()
                delays = iter((0.001, 0.004, 0.016, 0.064) if retry else ())
                while True:
                    try:
                        os.replace(tmp, target)
                        return True
                    except PermissionError as exc:
                        delay = next(delays, None)
                        if getattr(exc, "winerror", None) not in (5, 32) or delay is None:
                            return False
                        time.sleep(delay)
            finally:
                tmp.unlink(missing_ok=True)

        with ThreadPoolExecutor(2) as pool:
            outcomes = list(pool.map(publish, range(2)))
        intact = target.exists() and target.read_bytes() in versions
        return all(outcomes), intact, bool(list(target.parent.glob("*.tmp")))


if __name__ == "__main__":
    for retries in (False, True):
        pairs, files, leftovers = map(sum, zip(*(attempt(retries) for _ in range(50))))
        print(f"retry={retries}  both={pairs}/50  intact={files}/50  leftovers={leftovers}")
