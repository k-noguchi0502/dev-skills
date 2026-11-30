---
name: architecture-decision
description: >-
  Record a decision that is expensive to reverse, including the forces and the
  consequences. Use when choosing a structure, a dependency, or a boundary
  that later changes will have to live with.
license: MIT
metadata:
  practices: [architecture decision record]
  reason: >-
    Teams rediscover the same tradeoff when the reason lives in chat. A short
    decision record is the practice that keeps the reason next to the code.
  reason_ja: >-
    理由がチャットにあると、チームは同じトレードオフをやり直す。短い決定記録が、理由をコードのそばに残すやり方。
  relates_to:
    - name: api-contract
      because: A boundary decision shows up as a contract the next change must extend.
    - name: technical-writing
      because: The record is a document with one decision, not a tour of the system.
---

# Architecture decision

Write a record only when reversing the choice later would be expensive. A local refactor does not need one.

## Steps

1. Copy [templates/adr.md](templates/adr.md) and fill every section. Delete a section only when it truly does not apply, and say why.
2. Context is the force, not a history of meetings. Decision is the choice in one paragraph. Consequences name what gets easier, what gets harder, and what this choice refuses.
3. List the real alternative you did not pick and the one fact that eliminated it.
4. Status starts as `proposed` until the change that implements it lands, then `accepted`.
5. Put the file where the repository already keeps decisions. If it has no place yet, use `docs/adr/` and a sequence number.

## Done when

A new teammate can implement the next change without asking why this shape exists.
