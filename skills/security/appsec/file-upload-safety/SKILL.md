---
name: file-upload-safety
description: >-
  Accept uploaded files without letting them overwrite paths, execute, or
  exhaust storage. Use when adding an upload endpoint, storing user files,
  extracting archives, or serving uploaded content back.
license: MIT
metadata:
  practices: [upload validation, path traversal prevention]
  reason: >-
    Uploads combine untrusted names, untrusted bytes, and server storage.
    The failures repeat across stacks: traversal, executable content, and unbounded size.
  reason_ja: >-
    アップロードは、信用できない名前と中身とサーバのストレージを組み合わせる。どの基盤でも同じ失敗が起きる。パストラバーサル、実行可能な内容、上限のない大きさ。
  relates_to:
    - name: input-validation
      because: Size, type, and count limits are validation at the upload boundary.
    - name: access-control
      because: Each stored file needs an owner check when it is read back.
---

# File upload safety

## Steps

1. Limit size and count before reading the body fully.
2. Ignore the client filename for storage. Generate the stored name. Keep the original name only as display metadata.
3. Check the type from content (magic bytes) against an allowlist, not only the extension or the declared content type.
4. Store outside the web root or in object storage. Never in a directory the server executes.
5. Serve uploads with `Content-Disposition: attachment` or a safe content type, `X-Content-Type-Options: nosniff`, and from a separate domain when they can contain HTML or SVG.
6. Archives: reject entries whose resolved path leaves the target directory, and cap total extracted size and file count.
7. Check that the requester may read the file each time it is served.

## Done when

A file with a traversal name, a wrong real type, or an oversize body is rejected, and stored files cannot be executed by the server.
