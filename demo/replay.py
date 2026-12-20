"""Run the isolated order-dependence fixture. No network or third-party packages."""
import csv
import io
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
TESTS = ("TestAddItem", "TestEmptyCart", "TestSubtotal")


def observe(seed):
    command = ["go", "test", "-tags=orderdemo", "-json", "-count=1",
               f"-shuffle={seed}", "."]
    result = subprocess.run(command, cwd=ROOT, capture_output=True,
                            text=True, encoding="utf-8", timeout=120)
    events = [json.loads(line) for line in result.stdout.splitlines()]
    order = [e["Test"] for e in events if e["Action"] == "run"]
    outcomes = {e["Test"]: e["Action"] for e in events
                if "Test" in e and e["Action"] in ("pass", "fail")}
    if sorted(order) != sorted(TESTS) or outcomes.keys() != set(TESTS):
        raise RuntimeError(f"Unexpected test set for seed {seed}: {result.stderr} {result.stdout}")
    failed = order.index("TestAddItem") < order.index("TestEmptyCart")
    expected = {test: "pass" for test in TESTS}
    if failed:
        expected["TestEmptyCart"] = "fail"
    if outcomes != expected or result.returncode != int(failed):
        raise RuntimeError(f"Unexpected result for seed {seed}: {result.stdout}")
    return [seed, " > ".join(order), *(outcomes[t] for t in TESTS)]


def main():
    version = subprocess.check_output(["go", "version"], text=True).strip()
    print(version, file=sys.stderr)
    rows = [observe(seed) for seed in range(1, 13)]
    if {row[3] for row in rows} != {"pass", "fail"}:
        raise RuntimeError("No change in outcome observed. Inspect the Go version and ordering.")
    report = io.StringIO(newline="")
    writer = csv.writer(report, lineterminator="\n")
    writer.writerow(["seed", "execution_order", *TESTS])
    writer.writerows(rows)
    print(report.getvalue(), end="")
    print(f"Validated {len(rows)} runs, {sum(r[3]=='fail' for r in rows)} failures.",
          file=sys.stderr)


if __name__ == "__main__":
    main()
