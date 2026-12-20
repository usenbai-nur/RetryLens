# Comparison of existing systems

The comparison follows one task. A reviewer has two saved attempts of a Go test job and needs to explain which individual test changed outcome. The entries describe documented workflows. A manual step means that the reviewer must supply the link between the records in this workflow. It does not rule out extensions or custom scripts.

Table 3   Four ways to investigate a failed Go job

|Criterion|Go test [5], [6]|gotestsum [13]|GitHub Actions [14]|flakestat [15], [16]|
|---|---|---|---|---|
|Primary unit|Package or named test|Test and package summary|Workflow, job or step|Test history|
|Input|Go package and test flags|Go test event stream|Configured workflow and job logs|JUnit XML in the Go guide|
|Retry control|Repeat a command or set a count|Retry failed tests up to a limit|Rerun failed jobs, one job or a workflow|Run repeated trials or load existing files|
|Revision context|Record revision separately|Attach revision to saved output|Rerun keeps original SHA and ref|Weights same-commit evidence more heavily|
|Mixed outcomes|Compare events manually|Inspect failures and retry results|Inspect individual job logs|Scores disagreement across runs|
|Saved evidence|JSON event stream|JSON or JUnit file|Workflow attempts and logs|Local history and ranked reports|
|Local use|Go toolchain|Local command|GitHub workflow service|Local binary|
|Extra step for saved Go JSON|Match tests across files|Group files by revision and runner|Retain test output from each attempt|Convert to JUnit for the documented path|

## Where a new tool is justified

For an immediate retry, gotestsum already covers the main need. GitHub Actions preserves the revision when a job is retried, but a job can pass without executing the same set of tests. A job status alone cannot answer the review question.

The closest alternative is flakestat. It already ranks inconsistent results, supports local use and considers commit context. RetryLens is worth building only if direct Go JSON import, strict separation of revisions and a link to the exact event save reviewers time. If teams already retain JUnit and need a ranked history, adopting flakestat may cost less. This project compares review time against manual log inspection. A direct comparison with flakestat would be needed to claim an advantage over that tool.

