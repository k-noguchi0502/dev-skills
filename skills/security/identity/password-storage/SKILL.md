---
name: password-storage
description: >-
  Store passwords with a slow, salted password hash and upgrade old hashes on
  sign-in. Use when creating a user table, changing how passwords are hashed,
  or migrating credentials from another system.
license: MIT
metadata:
  practices: [Argon2id, bcrypt, scrypt]
  reason: >-
    Password databases leak. A slow salted hash is what keeps a leak from
    becoming every user's password, and the recommended algorithms are the same worldwide.
  reason_ja: >-
    パスワードのデータベースは漏れる。遅いソルト付きハッシュが、漏洩を全利用者のパスワード流出にしない。推奨されるアルゴリズムは世界共通。
  relates_to:
    - name: authentication
      because: Sign-in verifies against this hash and is where rehashing happens.
    - name: cryptography-use
      because: A general-purpose hash like SHA-256 is the wrong primitive here.
---

# Password storage

## Steps

1. Use Argon2id. If the platform lacks it, use scrypt or bcrypt. Use the project's maintained library, not hand-written code.
2. Let the library generate a unique salt per password and store its encoded output, which includes parameters.
3. Choose cost parameters that take noticeable time on production hardware, and record them in configuration.
4. Never store plaintext, reversible encryption, or a fast hash such as MD5, SHA-1, or plain SHA-256.
5. On successful sign-in, if the stored hash uses old parameters or an old algorithm, rehash and save.
6. Compare with the library's verify function, which is constant-time.
7. Accept long passwords and all characters. Check new passwords against a breached-password list if the project has one.

## Done when

The stored value is an encoded slow hash with parameters, and an old hash is upgraded on the next sign-in.
