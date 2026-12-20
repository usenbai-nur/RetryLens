# Evidence of relevance

## Evidence from developers

Gruber and Fraser surveyed 335 professionals. Respondents were more concerned about losing trust in test results than about the cost of reruns [1]. Parry et al. combined 170 survey responses with 38 Stack Overflow threads and found that developers who encountered flaky tests more often might also ignore genuine failures [2]. Both studies support showing the first failure beside a later pass. Neither establishes the demand at Astana IT University.

A cross-language study includes Go and identifies concurrency and network issues as important causes to consider [3]. A Go contributor also reported that repeated runs kept the same order while they were debugging a dependency between tests [4]. This motivates recording the actual order and seed when available.

## A controlled Go experiment

The example in demo/fixture_test.go deliberately shares a cart counter. TestAddItem increments it and leaves it set. TestEmptyCart expects zero. Each of 12 separate invocations used Go 1.23.0 on Windows amd64, the same source and a different shuffle seed from 1 to 12. The command used -count=1 to disable caching and -json to record individual events [5], [6].

|Observed execution order|Seeds|Passes¹|Failures¹|
|---|---|---|---|
|Add item before empty cart|1, 3, 5, 6, 8, 10, 12|0|7|
|Empty cart before add item|2, 4, 7, 9, 11|5|0|

¹ Counts refer to TestEmptyCart. The other two tests passed in all 12 runs. The full record is in demo/observed.csv.

Seed 1 failed and seed 2 passed. Looking only at the second run would hide the shared state. Giving each test its own cart would remove this dependency. The experiment demonstrates a mechanism under controlled variation. Its failure rate cannot estimate how often student projects encounter this problem.

## Local user evidence and scope decision

No local interviews or client agreement are recorded yet. The working assumptions are that students can save both attempts and that locating the original failure takes longer than they would like. Discussions with three to five Go users will test these assumptions. If missing logs are the main obstacle, capturing both attempts will take priority over search filters.

