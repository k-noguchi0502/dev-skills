---
name: performance-change
description: >-
  Speed up a measured path by one hypothesis at a time. Use when the user asks
  to optimize, reduce latency, or cut memory, or when a measurement shows a
  regression.
license: MIT
metadata:
  practices: [measure before optimizing]
  reason: >-
    Profiles from every runtime tell the same story: cost sits in a few
    operations. Changing code before a measurement optimizes the author's guess.
  reason_ja: >-
    どの実行系のプロファイルも同じことを示す。コストは少数の操作に集まる。測る前の変更は、作者の推測を最適化する。
  relates_to:
    - name: observability
      because: The production question needs a metric or a trace, not a local anecdote alone.
    - name: systematic-debug
      because: A slow path is a hypothesis about a cause, checked by one change and the same measurement.
---

# Performance change

## Steps

1. Write the budget: which operation, which input size, and which number is too high.
2. Measure that operation before editing. Use the repo's benchmark or a trace. Record the number.
3. State one cause the measurement supports. Change only that.
4. Measure the same way. Keep the change only if the number moved and behavior tests still pass.
5. Do not add a cache, an index, or a parallel construct because it is generally faster. Add it because this measurement named it, and say what invalidates it.

## Done when

The before and after numbers are in the pull request, and the behavior a caller sees is unchanged unless the task was to change it.
