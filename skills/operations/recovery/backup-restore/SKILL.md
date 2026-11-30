---
name: backup-restore
description: >-
  Back up stored data and prove a restore against a non-production target.
  Use when adding backups, changing retention, or writing the restore steps
  for an incident.
license: MIT
metadata:
  practices: [restore drills]
  reason: >-
    A backup that has never been restored is an unverified copy. The useful
    record is a restore that produced data the application could read.
  reason_ja: >-
    一度も戻したことのないバックアップは、未確認のコピーである。役に立つ記録は、アプリケーションが読めたデータへ戻したこと。
  relates_to:
    - name: incident-response
      because: Restore is a mitigation, so the steps exist before the incident starts.
    - name: database-migration
      because: An old backup has the schema of that day, and coming forward is a migration.
    - name: personal-data
      because: Retention of a backup is retention of the personal data inside it.
---

# Backup and restore

## Steps

1. Name what a restore includes: the database, object storage, and the configuration needed to run. Do not restore an old secret into a log. Rotate secrets instead.
2. Take the backup with the database's consistent method. A copy of files under a live writer is not a backup.
3. Keep backups where a failure of the primary region or account does not delete them. Retention matches the personal-data rule for the people in the data.
4. Restore into a non-production target on a schedule. Check a count or a checksum the application understands, and record how long it took.
5. Write the restore commands in the runbook before an incident. During an incident, follow them. Do not invent the procedure while the service is down.
6. Restoring an old backup uses the schema stored in that backup, or the database-migration skill says how to bring it forward.

## Done when

A restore onto a non-production target has succeeded, the duration is known, and the runbook contains the commands that were used.
