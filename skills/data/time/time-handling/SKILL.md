---
name: time-handling
description: >-
  Store instants, calendar dates, and local times as different values, with an
  explicit zone. Use when adding timestamps, deadlines, birthdays, or
  scheduling, or when the user mentions time zones, UTC, or daylight saving.
license: MIT
metadata:
  practices: [zone-aware instants, calendar dates]
  reason: >-
    An instant, a calendar date, and a local time are different values. Storing
    all of them as a naive timestamp drops the zone and breaks across daylight-saving time.
  reason_ja: >-
    瞬間、暦日、現地時刻は別の値である。全部を素朴なタイムスタンプで保存するとタイムゾーンが落ち、夏時間をまたいで壊れる。
  relates_to:
    - name: internationalization
      because: Display converts an instant into the reader's zone. Storage does not.
    - name: sql-query
      because: The column type has to keep the instant or the date the query compares.
    - name: api-contract
      because: A timestamp in a contract has to say whether it is an instant with an offset or a calendar date.
---

# Time handling

## Steps

1. Store an instant as UTC in a zone-aware type, such as `timestamptz`, an offset, or an epoch. Do not store a naive local timestamp.
2. A calendar date, such as a birthday or a day a rule means, is a date, not midnight UTC. "End of the day" names the zone it ends in.
3. Convert to the reader's zone at display, through the internationalization skill. Do not format with the server's local zone.
4. APIs use ISO 8601. An instant includes an offset or `Z`.
5. A duration is not a datetime. Adding 24 hours is not "tomorrow" across a daylight-saving change. Do civil arithmetic in the named zone, with a library the project already uses.
6. Do not parse a string that has no offset as UTC on one machine and as local time on another.
7. If the code adds or compares local times, test a daylight-saving gap and a repeated hour.

## Done when

The stored value keeps its instant or its calendar date, the API says which one it is, and a zone change does not move the meaning.
