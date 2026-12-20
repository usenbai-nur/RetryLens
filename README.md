# RetryLens for investigating Go test failures

RetryLens is a proposed local review tool for small teams using Go and continuous integration. It will compare individual test outcomes across attempts of the same revision and configuration. A reviewer will be able to inspect the source events without changing the result of a job.

## Current status

This is the individual PA1 design package. The executable part is a controlled demonstration of test dependence on execution order. The planned importer, SQLite store and HTML report are described in the design documents.

## Project records

- [Charter and project proposal](docs/charter.md)
- [Evidence and scope decision](docs/evidence.md)
- [Literature review and publication tables](docs/literature.md)
- [Existing systems comparison](docs/systems.md)
- [Technology comparison and logic](docs/technology.md)
- [MVP, scope, schedule and acceptance tests](docs/scope.md)
- [Numbered sources for all documents](docs/references.md)
- [Task board with ownership](docs/board.md)

## Reproduce the PA1 observation

Use Go 1.23.0 for the original shuffle order. The replay script requires Python 3.9 or newer and uses only the standard library. From the repository root run the following command.

```powershell
python demo/replay.py
```

On Windows, the Python launcher also accepts `py -3 demo/replay.py`. The script starts twelve separate runs, checks the order of the three tests against their outcomes and prints a CSV table to standard output. Diagnostics go to standard error. Compare the output with [the observed runs](demo/observed.csv). Go versions can differ in their shuffle implementation.

For a two-run demonstration without Python, run each command individually from the repository root.

```powershell
Set-Location demo
go test -tags=orderdemo -count=1 -shuffle=1 -v .
go test -tags=orderdemo -count=1 -shuffle=2 -v .
```

The first command using Go 1.23.0 produces an intentional test failure. The second passes. The build tag isolates this demonstration from ordinary tests. Both commands execute the same source.

## Interpretation

In [the fixture](demo/fixture_test.go), TestAddItem leaves a nonzero package variable behind. TestEmptyCart assumes the counter is zero. When it runs second relative to TestAddItem it fails. Seven of twelve seeds exposed this ordering. TestSubtotal acts as an independent control. The fix would be a fresh cart per test. These observations concern only the demonstration.

## Handling data

Keep credentials, private logs, personal details and raw discussion notes out of version control. Only anonymised findings belong in the evidence summary. The original report is supplied separately for university submission.
