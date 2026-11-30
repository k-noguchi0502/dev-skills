---
name: access-control
description: >-
  Check on the server that the caller may perform this action on this object,
  for every request. Use when adding an endpoint, a query by ID, an admin
  action, multi-tenant data access, or role and permission logic.
license: MIT
metadata:
  practices: [deny by default, object-level authorization]
  reason: >-
    Broken access control tops the OWASP Top 10. The common bug is checking that
    a user is signed in but not that the object belongs to them.
  reason_ja: >-
    アクセス制御の不備は OWASP Top 10 の首位。よくあるバグは、ログインは確認しても、その対象がその人のものかを確認しないこと。
  relates_to:
    - name: secure-change
      because: Authorization is the first check in a security-sensitive review.
    - name: authentication
      because: Authorization trusts the identity that authentication established.
    - name: threat-modeling
      because: The model names which actors may reach which objects.
---

# Access control

## Steps

1. Deny by default. A new route or field is inaccessible until a rule allows it.
2. Check on the server for every request. Hiding a button is not a control.
3. Check the object, not just the role: load the record scoped by tenant or owner (`WHERE id = ? AND tenant_id = ?`), or verify ownership after loading.
4. Put the decision in one place the project already uses: a policy function, middleware, or guard. Do not scatter ad hoc checks.
5. Do not take the role, tenant, or user ID from the request body when the session already knows it.
6. Bulk and list endpoints filter by the same rule as single-object endpoints.
7. Test: another tenant's ID returns not found or forbidden, and a lower role cannot call the admin action.

## Done when

Every new object access is scoped to the caller, and a test proves another caller is refused.
