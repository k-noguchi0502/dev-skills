---
name: better-auth
description: >-
  Set up or change Better Auth in a TypeScript app: the auth instance, the
  database adapter and schema, the route handler, sessions on the server, and
  plugins, without switching off its CSRF and origin checks. Use when code
  imports better-auth, the repo has an auth.ts with betterAuth(), or the user
  mentions Better Auth, sign-in, OAuth providers, or auth plugins in a
  TypeScript project.
license: MIT
metadata:
  practices: [Better Auth 1.x, OWASP ASVS V3 session management]
  reason: >-
    Better Auth puts sign-in, sessions, and OAuth in the application's own
    database, so its configuration is security code. The mistakes are
    predictable: a session checked only by cookie presence, CSRF or origin checks
    disabled to make a client work, and a schema not regenerated after a plugin is added.
  reason_ja: >-
    Better Auth はサインイン、セッション、OAuth をアプリ自身のデータベースに置くので、その設定はセキュリティのコードになる。誤りは予測できる。Cookie があるかだけでセッションを判定する、クライアントを動かすために CSRF や Origin の検査を切る、プラグインを足したのにスキーマを生成し直さない。
  relates_to:
    - name: authentication
      because: Better Auth implements the flows; the general rules decide which ones to offer and how they fail.
    - name: session-management
      because: Cookie attributes, expiry, and revocation are configured here but judged by that skill.
    - name: drizzle
      because: With the Drizzle adapter, the auth tables are a Drizzle schema with Drizzle migrations.
    - name: hono
      because: A Hono backend mounts the Better Auth handler and must order cors before it.
    - name: keycloak
      because: An app that already delegates login to Keycloak should not gain a second user store.
---

# Better Auth

Better Auth's API changes between minor releases. Read the docs for the version in the lockfile before writing config: start at `https://better-auth.com/llms.txt`, or use the Better Auth MCP server if the session has it. The maintainers keep more detailed per-plugin guides at `https://github.com/better-auth/skills`; read them there when a plugin needs more than this skill covers.

## Steps

1. Find the installed version and the existing setup. Look for `betterAuth(` (usually `auth.ts` in the root, `lib/`, `utils/`, or `src/`) and `createAuthClient(`. Extend what is there; do not create a second instance.
2. Secrets and URL come from the environment.
   - `BETTER_AUTH_SECRET`: at least 32 random characters, for example from `openssl rand -base64 32`. Never commit it, and never reuse a development value in production.
   - `BETTER_AUTH_URL`: the public base URL. Set `secret` or `baseURL` in code only when the environment cannot provide them.
3. Database. Pass the app's existing connection or ORM instance; Better Auth uses adapter model names, not table names.
   - Drizzle: use the adapter import that matches the installed docs. Current releases ship it as `@better-auth/drizzle-adapter`; older ones exported `better-auth/adapters/drizzle`. `provider` must match the driver (`"pg"`, `"mysql"`, or `"sqlite"`).
   - Generate the schema with `npx auth@latest generate`, then create and review the migration with the ORM's own tool. With the built-in Kysely adapter, `npx auth@latest migrate` applies it.
   - Run generation again after adding, removing, or configuring a plugin. A plugin without its tables fails only at runtime.
4. Mount the handler on one catch-all path (default `/api/auth/*`).
   - Next.js App Router: `export const { GET, POST } = toNextJsHandler(auth)` from `better-auth/next-js`.
   - Hono: `app.on(["GET", "POST"], "/api/auth/*", (c) => auth.handler(c.req.raw))`. Register `cors` before this route, with an explicit origin and `credentials: true`.
   - Check it: `GET /api/auth/ok` returns `{ "status": "ok" }`.
5. Check the session on the server in every protected route, action, and loader: `await auth.api.getSession({ headers })`. A proxy or middleware may redirect on `getSessionCookie()` for speed, but that only proves a cookie exists. Do not authorize with it.
6. Authorize after authenticating. A session says who the user is, not what they may do. Check ownership or role on each resource.
7. Client: `createAuthClient` from `better-auth/react` (or the matching framework entry). Client plugins mirror server plugins. Infer types with `typeof auth.$Infer.Session` instead of redeclaring the user shape.
8. Plugins: import each from its own path (for example `better-auth/plugins/two-factor`) and add the client counterpart. Read the plugin page for the installed version; options differ between releases.

## Security settings to keep

- Keep the CSRF and origin checks on. Do not set `advanced.disableCSRFCheck` or `advanced.disableOriginCheck` to get a client working. Add the client's exact origin to `trustedOrigins` instead. Use a wildcard only for a domain the project controls.
- Keep cookies secure in production. Enable `crossSubDomainCookies` only when the subdomains share one trust boundary.
- Rate limiting is on in production. On serverless or multiple instances, set `rateLimit.storage` to `"database"` or secondary storage. Memory storage resets on every instance.
- Behind a proxy, set `advanced.ipAddress.ipAddressHeaders` to the header your proxy actually sets. Otherwise rate limits and audit records use the proxy's address.
- Email verification and password reset need real `sendVerificationEmail` and `sendResetPassword` handlers. Do not log the token or the link in production.
- Account linking and email change are opt-in. Enable them only with verified email on both sides.

## Done when

- The handler answers `/ok`, and sign-up, sign-in, and sign-out work end to end.
- Every protected server path calls `getSession` and authorizes the resource.
- The generated schema matches the enabled plugins, and its migration has been reviewed.
- No CSRF or origin check is disabled, and the secret comes from the environment.
