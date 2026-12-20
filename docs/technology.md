# Technology choices and design

## Baseline and alternatives

The baseline is a developer reading two saved Go JSON logs with a text editor and search. The developer matches the revision, environment, package, full test name and outcomes, then records the relevant lines. Both evaluation conditions receive the same files and metadata.

Table 4   Decisions for a single developer working offline

|Decision|Alternatives considered|Choice and tradeoff|
|---|---|---|
|Implementation|Go command or Python script|Use Go for the importer and report command. Python already handles the demonstration script. Go keeps the distributed tool on the target team’s existing toolchain and permits typed event records [6].|
|Persistence|Rescan files, use SQLite or run PostgreSQL|Use SQLite for indexed lookups and a unique attempt key. A rescan needs no schema but repeats work. PostgreSQL adds a service. SQLite allows only one writer at a time, which suits serial imports [17].|
|Data collection|Read saved files or fetch logs through a GitHub API client|Start with files plus a small metadata manifest. This works offline and avoids account setup. The workflow must save a file even when tests fail, and missing attempts must remain visible.|
|Report delivery|Terminal summary, static HTML or a hosted web app|Generate a self-contained HTML file with Go templates [18]. It can link to event details and open offline. A terminal is faster for one result. A hosted app offers sharing but adds deployment work.|

## From an event to a review decision

Each import pairs the event file with a repository ID, full commit SHA, workflow run and attempt, job, Go version, operating system, architecture and runner profile. The parser streams events, retains the source line numbers and distinguishes package events from named tests [6]. The importer rejects duplicate attempt identities and rolls back malformed files.

The grouping key combines the repository, commit, job configuration, environment profile, package and full test path. Run and attempt identify separate observations. The shuffle seed is displayed as context so that different orders can be compared. An incomplete profile is flagged as insufficient evidence. Skips and missing tests contribute no pass or failure.

The report marks a group as mixed only if distinct attempts show both a pass and a failure. With just one outcome type it shows passes only or failures only. With no valid outcome it reports insufficient evidence. It keeps package errors separate and escapes test names in HTML [18]. Exported reports omit raw log text by default. A reviewer can locate the original record using its file name and line number.

