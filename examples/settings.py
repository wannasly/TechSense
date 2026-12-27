"""Contrast explicit values with absent fields. Run with or without --fixed."""
from argparse import ArgumentParser


def merge(profile, patch, fixed):
    result = profile.copy()
    for key, previous in profile.items():
        value = patch.get(key)
        if fixed:
            result[key] = previous if value is None else value
        else:
            result[key] = value or previous
    return result


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fixed", action="store_true", help="preserve explicit falsy values")
    args = parser.parse_args()
    base = dict(alerts=True, delay=5, signature="old", tags=["dev"], theme="dark", volume=8)
    change = dict(alerts=False, delay=0, signature="", tags=[], theme=None)
    actual = merge(base, change, args.fixed)
    expected = dict(alerts=False, delay=0, signature="", tags=[], theme="dark", volume=8)
    for key, value in expected.items():
        status = "OK" if actual[key] == value else "MISMATCH"
        print(f"{key:10} expected {value!r:10} got {actual[key]!r:10} {status}")
