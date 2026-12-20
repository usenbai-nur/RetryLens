# Scope and acceptance plan

## Proposed minimum viable product

The proposed minimum viable product (MVP) supports one repository at a time, uncached Go test JSON, a run manifest, local storage and a filterable HTML file. A sample GitHub Actions workflow will retain each attempt even on failure. The workflow will preserve the test exit status. It will neither rerun tests automatically nor change merge rules. Other languages, automatic repair, hosted accounts and predictive scoring are outside the ten-week scope.

Table 5   Acceptance tests for week 10

|Measure|How it will be tested|Target|
|---|---|---|
|Outcome accuracy|Use 40 labelled cases, ten each for mixed, failure only, pass only and insufficient evidence. Include skips and subtests.|At least 38 correct and no false mixed flags|
|Data integrity|Repeat ten imports. Try ten malformed files and ten pairs with different revisions or runner profiles.|No duplicate rows, partial writes or cross-group matches|
|Traceability|Follow the first failure and subsequent pass in each of ten mixed histories back to the original events.|20 of 20 event locations correct|
|Performance|On a 16 GB laptop, time five fresh imports of 100,000 events, including report generation. Record versions and input size.|Median time at most 10 seconds|
|Review effort|Four Go users each solve two matched cases per method. Alternate the starting method and swap case sets between users.|At least 7 of 8 tool answers correct, no accuracy loss and at least 25% lower median time|

A correct answer gives the full test path, outcome pattern and attempt IDs. Time runs from opening the task to submitting an answer. Calculate the reduction as 100 × (baseline median − tool median) / baseline median. Publish all timings, including mistakes. Four reviewers can reveal usability problems, but cannot establish a population effect.

## Work plan for ten weeks

|Weeks|Work and deliverable|Hours|
|---|---|---|
|1–2|Problem definition, source review, user discussions and scope decision|30|
|3–4|Manifest, event parser, input validation and fixture tests|30|
|5–6|SQLite import, grouping rules and labelled cases|30|
|7–8|Offline report, CI example and review tasks|30|
|9–10|Timing study, corrections, documentation and defence|30|

Total planned effort is 150 hours. If time runs short, remove optional filters before reducing data integrity tests.

