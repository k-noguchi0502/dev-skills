---
name: keycloak
description: >-
  Change Keycloak realms, clients, or the Terraform that runs Keycloak without
  committing secrets or accepting tokens from the wrong realm. Use when the
  repo configures Keycloak, a client uses a Keycloak issuer, or the user
  mentions realms, OIDC clients, or the Keycloak admin API.
license: MIT
metadata:
  practices: [Keycloak, OIDC, PKCE]
  reason: >-
    The organization runs Keycloak on Amazon EKS and describes that layout in
    Terraform. A hand edit in the admin console drifts from the next apply, and
    a realm export checked in with client secrets publishes those secrets.
  reason_ja: >-
    この組織は Keycloak を Amazon EKS 上で動かし、その構成を Terraform で書いている。管理コンソールだけの変更は次の apply で戻り、クライアントシークレット入りのレルムエクスポートは秘密を公開する。
  relates_to:
    - name: terraform-style-guide
      because: The cluster and the realm resources are Terraform and follow HashiCorp's workflow.
    - name: authentication
      because: Keycloak is the login authority. The app still has to validate the token and authorize the action.
    - name: better-auth
      because: An app that already stores users in Better Auth is not also given a Keycloak user store.
---

# Keycloak

## Steps

1. Find the existing Terraform or Kubernetes manifests before creating a realm, a client, or a cluster. Change those. Do not stand up a second Keycloak to fix one client.
2. Keep client secrets, admin passwords, and user passwords out of git. Read them from the secret manager the stack already uses. A realm export that includes credentials does not get committed.
3. Choose the client type from who holds the secret. A server uses a confidential client. A browser app uses a public client with PKCE. Redirect URIs are exact origins already owned by the app, plus the local development origin the project already allows. Do not add a wildcard redirect.
4. The API checks the token against that realm's issuer and JWKS. A token from another realm, or a token whose signature was not checked, is rejected.
5. Prefer the Terraform provider or the admin API over clicking production settings. A console change that Terraform does not know about is reverted on the next apply. Record the intended change in the same module.
6. If the application already uses Better Auth, do not add Keycloak beside it unless the task is to replace one with the other. Say which store is authoritative.

## Done when

The realm change is represented in the existing Terraform, no new secret is in the diff, and the API rejects a token from the wrong issuer.
