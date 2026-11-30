---
name: phoenix-liveview
description: >-
  Change a Phoenix 1.8 LiveView, HEEx template, context, or Ecto schema without
  moving writes into the template. Use when the app has mix.exs dependencies on
  phoenix, phoenix_live_view, or ecto_sql, or the user mentions LiveView, HEEx,
  or a Phoenix context.
license: MIT
metadata:
  practices: [Phoenix 1.8, LiveView 1.2, Ecto]
  reason: >-
    The organization has a Phoenix 1.8 and LiveView 1.2 application. LiveView
    bugs here come from treating the socket assign as a database and from
    copying pre-1.7 string-template examples.
  reason_ja: >-
    この組織には Phoenix 1.8 と LiveView 1.2 のアプリがある。ここで起きる不具合は、ソケットの assign をデータベースのように扱うことと、1.7 より前の文字列テンプレートの例を写すことから来る。
  relates_to:
    - name: database-migration
      because: Ecto migrations still need an expand-and-contract plan.
    - name: authentication
      because: A live route needs the same session check as any other authenticated page.
    - name: accessibility
      because: HEEx still needs names, keyboard use, and focus for the new controls.
---

# Phoenix LiveView

This app is Elixir 1.17, Phoenix 1.8, LiveView 1.2, Ecto, and Bandit. Match those versions. The asset pipeline is already Tailwind. Do not add another CSS framework.

## Steps

1. Add a page as a `live` route and a LiveView module. Render HEEx function components. Do not build HTML with string concatenation.
2. Read data in `mount` or `handle_params`. Handle a user action in `handle_event`. Do not write to the database from the template.
3. Put writes in a context module and validate them with a changeset. The LiveView calls the context and puts the changeset or the result on an assign.
4. A collection that grows or shrinks uses a stream. Do not replace a large assign on every small event.
5. Check the session in `on_mount` or a plug on the live session, then authorize the record inside the context. A hidden button is not authorization.
6. Run `mix test` for the context and the LiveView, and `mix precommit` when the repo defines it.

## Done when

The new event is covered by a test, invalid input returns the changeset to the form, and the template does not call `Repo`.
