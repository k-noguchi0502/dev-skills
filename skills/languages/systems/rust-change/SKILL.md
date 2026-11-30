---
name: rust-change
description: >-
  Change Rust with typed errors, no new unwrap on fallible paths, minimal
  unsafe, and clippy-clean code. Use when editing Rust crates, Cargo.toml, or
  build scripts.
license: MIT
metadata:
  practices: [Result-based errors, cargo clippy, rustfmt]
  reason: >-
    Rust is increasingly used for systems, CLIs, and security-sensitive
    components. Its guarantees hold only as long as code avoids panics and unchecked unsafe.
  reason_ja: >-
    Rust はシステム、CLI、セキュリティ上重要な部品で使われることが増えている。その保証は、パニックと検証されない unsafe を避ける限りにおいて成り立つ。
  relates_to:
    - name: error-handling
      because: Result and the question mark operator are Rust's boundary error handling.
    - name: test-design
      because: Unit tests sit next to the code and integration tests in tests/.
    - name: concurrency
      because: Send, Sync, and async runtimes shape shared-state choices.
---

# Rust change

## Steps

1. Run `cargo fmt` and `cargo clippy` with the project's settings. Fix warnings in code you touch.
2. Return `Result` from fallible functions. Use the project's error type (`thiserror` for libraries, `anyhow` for applications if already used) and add context.
3. Do not add `unwrap` or `expect` on input, I/O, or network results. Keep them only where an invariant guarantees success, with a message that states the invariant.
4. Avoid `unsafe`. If required, keep the block small and write a `// SAFETY:` comment naming the invariant.
5. Prefer borrowing to cloning. Clone when it makes ownership clear and the cost is small.
6. Add dependencies with `cargo add` and minimal features.
7. Run `cargo test` for the affected crate.

## Done when

The crate is fmt and clippy clean, new fallible paths return errors instead of panicking, and tests cover the change.
