# RetryLens for investigating Go test failures

Project proposal and individual charter

A Go test fails in continuous integration (CI). The developer retries the job without changing the code, and the job turns green. Did the same test pass, did the second run skip it, or did the first job fail before the test even started? A reviewer needs that distinction before approving the change.

## Problem and target users

A flaky test can pass and fail without a change to the test or the code it exercises [1]. Student teams that build Go services may have only the job summaries and separate log files when discussing a failed build. A passing retry can hide the first failure. A failure in a different package can also look like a repeat when two tests share a name. Surveys link intermittent failures to lost trust and the risk of dismissing genuine defects [1], [2].

The primary user is a student debugging a pull request. A teammate reviewing the change needs a concise record of the attempts. A teaching assistant can use the same record to explain why a retry passed. The frequency of this problem in the target group still needs local evidence.

## Aim and objectives

Build a local tool that reads saved Go test events and shows which tests both passed and failed on the same revision under comparable conditions. The original CI result remains visible.

|Deadline|Objective|Evidence of completion|
|---|---|---|
|Week 4|Import uncached Go test runs with revision and environment details.|Parser tests and a rejected input log|
|Week 6|Distinguish mixed outcomes from repeated failures, skips and missing results.|A labelled set of 40 cases with expected outcomes|
|Week 8|Produce a searchable report with links back to the contributing attempts.|Offline HTML report and a sample CI workflow|
|Week 10|Compare review time and accuracy against reading the original logs.|Anonymised task scores and a timing summary|

## Ownership and starting point

The individual developer is the sole project member and is responsible for requirements, design, implementation, testing and the defence. The project starts from scratch. The PA1 experiment demonstrates a failure pattern. The importer, database and report generator remain planned work.

