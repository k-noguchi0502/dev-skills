---
name: cryptography-use
description: >-
  Use vetted high-level cryptography APIs for encryption, signing, hashing, and
  random values, with modern algorithms and managed keys. Use when encrypting
  data, signing tokens, generating random identifiers, or configuring TLS.
license: MIT
metadata:
  practices: [authenticated encryption, CSPRNG, TLS 1.2+]
  reason: >-
    Cryptography fails quietly: a wrong mode or a reused nonce looks fine in
    tests. High-level libraries and current algorithms remove most of those choices.
  reason_ja: >-
    暗号は静かに失敗する。誤ったモードや再利用した nonce もテストでは正常に見える。高水準ライブラリと現行のアルゴリズムが、その選択のほとんどを取り除く。
  relates_to:
    - name: password-storage
      because: Passwords need a password hash, not encryption or a fast hash.
    - name: secrets-management
      because: Keys are secrets and need storage and rotation.
---

# Cryptography use

## Rules

- Do not design a scheme. Use a high-level library (libsodium, Tink, the platform's AEAD API).
- Encryption: authenticated encryption such as AES-GCM or ChaCha20-Poly1305 with a unique nonce per message. Do not use ECB, unauthenticated CBC, or a hard-coded IV.
- Signatures and MACs: Ed25519 or ECDSA P-256 for signatures, HMAC-SHA-256 for MACs. Compare MACs in constant time.
- Hashing for integrity: SHA-256 or better. MD5 and SHA-1 only for non-security checksums.
- Random values for tokens, IDs, and keys: the OS CSPRNG (`secrets`, `crypto.randomBytes`, `crypto/rand`, `SecureRandom`). Never `Math.random` or `random`.
- TLS: version 1.2 or later, certificate verification on. Never disable verification to fix an error.
- Keys come from a key management service or secret store, have an owner, and can rotate. Record the key version with the ciphertext.

## Done when

Each primitive in the diff is a modern, library-provided choice, and no key, nonce, or verification setting is hard-coded.
