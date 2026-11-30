---
name: systematic-debug
description: >-
  Debug by stating a hypothesis, predicting an observation, and changing one
  thing. Use when a failure is unexplained, a bug reproduces, or the user asks
  to debug, trace, or find a root cause.
license: MIT
metadata:
  practices: [scientific debugging]
  reason: >-
    Guessing spreads across every language and stack. A written hypothesis is
    the practice that keeps a fix tied to evidence.
  reason_ja: >-
    当てずっぽうは言語も基盤も問わず広がる。仮説を書くことが、修正を証拠に結び付けるやり方。
  relates_to:
    - name: ci-failure
      because: A red check is a failure with a log, which is the first observation.
    - name: observability
      because: Logs, metrics, and traces are the observations that confirm or kill a hypothesis.
---

# Systematic debug

## Steps

1. Write the failure as a difference: expected behavior, actual behavior, and the smallest input that shows it.
2. Reproduce it once before changing code. If you cannot, say what you tried and stop guessing at a fix.
3. State one hypothesis that predicts a new observation. Check that observation. Keep the hypothesis only if the observation matches.
4. Change one thing that the surviving hypothesis names. Run the same reproduction.
5. Record the cause in the commit or the ticket in one sentence. Delete temporary prints that are not part of the product.

## Done when

The same input fails before the change and passes after it, and you can say why.
