# What developers need after a retry

Three questions guide this review. Did a test change outcome? What caused the change? Can a developer safely proceed? RetryLens answers the first question and supplies evidence for the other two. The distinction matters because an intermittent production defect can also cause a test to alternate between passing and failing.

## Literature review

Table 1   Developer experience and causes

|Study and method|Relevant finding|Limit and design consequence|
|---|---|---|
|[1] Gruber and Fraser, 2022. Survey of 335 professionals.|Respondents wanted clearer histories of test outcomes and described a loss of confidence in tests.|Preferences do not demonstrate faster diagnosis. Show an attempt timeline and measure how long a review takes.|
|[2] Parry et al., 2022. Survey and analysis of public discussions.|Frequent exposure to flaky tests may make developers more willing to disregard a real failure.|The association does not establish causation. Keep the initial failure visible even when the final attempt passes.|
|[3] Barbosa et al., 2023. Issue analysis across five languages including Go.|The distribution of failure causes varies across languages. Asynchronous behaviour and network access matter for Go.|Reported issues favour failures people notice. Keep package and runner details without assigning a cause from the log alone.|
|[7] Tahir et al., 2023. Review of 109 academic and 91 practitioner sources.|Reruns are common in detection work. Much of the research focuses on Java, with frequent attention to test order and concurrency.|A review cannot validate a Go event parser. Use native Go fixtures to check package failures, subtests and skips.|

## How these findings change the interface

The first view should show the original failure, the later outcome and the number of comparable attempts. A reviewer can then inspect an attempt before deciding whether to reproduce it. For example, two failed executions followed by a skipped execution remain two failures. Counting the skipped test as a recovery would give the reviewer precisely the false reassurance that the surveys warn about [1], [2].

A list sorted by failure percentage alone would place a test that failed every time above one that changed outcome. Both deserve attention for different reasons. The report therefore separates persistent failures from mixed outcomes and shows the underlying counts.

# What repeated runs can establish

A retry is an observation under a particular configuration. Matching the commit rules out a tracked code change, but it leaves timing, execution order, data and machine load as possible explanations. The tool should preserve those differences wherever the logs expose them.

Table 2   Detection methods and their limits

|Study and method|Relevant finding|Limit and design consequence|
|---|---|---|
|[8] Li et al., 2023. Systematic generation of test orders.|Choosing orders to cover pairs of tests exposes dependencies that random sampling can miss.|The method actively changes order. A reader of saved logs cannot recover orders that never ran. Keep seeds and avoid claims of full coverage.|
|[9] Silva et al., 2024. Resource variation across 52 projects and 27 configurations.|Resource availability affected 46.5% of the flaky tests in their sample.|The subjects used Java, JavaScript and Python. Separate known runner profiles in Go and make no estimate of the Go percentage.|
|[10] Gruber et al., 2021. Empirical study of Python tests.|Their estimate for 95% confidence that a passing test was not flaky averaged 170 reruns.|That figure depends on their population and assumptions. Label a short passing history as passes observed, with its count.|
|[11] Parry et al., 2023. CANNIER evaluation on 89,668 Python tests.|Combining prediction with reruns reduced detection time by an order of magnitude in their evaluation.|The benefit concerns which tests to execute. RetryLens works after execution and needs no trained model.|
|[12] Li et al., 2025. FlakyGuard evaluation in an industrial Go repository.|The tool repaired 47.6% of reproducible flaky tests. Developers accepted 51.8% of the fixes in that evaluation.|Repair requires code context and validation. Keep generated patches outside the student project and export the evidence a maintainer needs.|

## Why a short history can mislead

Suppose a test fails independently with probability 0.05 per run. The chance of seeing five passes in a row is 0.95⁵, about 77%. This illustration assumes independent trials. Shared state can violate that assumption, as the cart example shows. A short passing history therefore warrants a count, with no declaration of stability. Conversely, a pass and a failure justify reporting a disagreement even when its cause is unknown.

