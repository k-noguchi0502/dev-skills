---
name: elysia
description: >-
  Add or change an Elysia 1.4 route, schema, or Eden client without losing the
  accumulated type of the app. Use when code imports elysia, @elysiajs/eden,
  @elysia/eden, or @elysiajs/openapi, or the user mentions Elysia or Eden.
license: MIT
metadata:
  practices: [Elysia 1.4, TypeBox, Eden]
  reason: >-
    Several of this organization's TypeScript services are Elysia 1.4 apps with
    Eden clients. Examples from Elysia 0.x drop the chained type, so the client
    compiles against a route that no longer exists.
  reason_ja: >-
    この組織の TypeScript サービスのいくつかは Elysia 1.4 と Eden クライアントで書かれている。0.x の例を使うとチェーンした型が消え、クライアントがもう無いルートに対してコンパイルされる。
  relates_to:
    - name: hono
      because: Hono is the other TypeScript HTTP framework here. Do not mount both styles in one app.
    - name: input-validation
      because: Elysia's t schema is the validation at the route boundary.
    - name: drizzle
      because: Some of these Elysia apps read and write through Drizzle.
---

# Elysia

The organization's Elysia apps are on 1.4 (`elysia` 1.4, `@elysiajs/openapi` 1.4). Read the installed version before copying an example. Do not apply 0.x recipes.

## Steps

1. Keep the app as one chain, `new Elysia().get(...).post(...)`, and pass that value through plugins. A handler file that does not return the `Elysia` instance drops the routes from the exported type.
2. Validate `body`, `query`, and `params` with `t` imported from `elysia`. A field the handler branches on needs a schema. Do not re-declare the same shape as a separate TypeScript interface and cast the request to it.
3. Export `export type App = typeof app` from the server entry the client imports. The Eden treaty is built from that type.
4. Use the Eden package that is already installed. Newer apps depend on `@elysiajs/eden`. Older ones depend on `@elysia/eden`. Do not add the other package beside it.
5. Keep `@elysiajs/openapi` and `@elysiajs/cors` as plugins on the same instance. Register `cors` before routes that the browser calls.
6. Return errors with Elysia's status helper and a schema the client can read. Do not throw a bare string.
7. Call Drizzle or Prisma from the handler or a function it calls. Do not open a database connection inside a schema or a plugin that runs on every request unless the app already does.

## Done when

A request that misses a required field is rejected before the handler, `tsc` accepts the Eden client for the changed route, and no second Eden package was added.
