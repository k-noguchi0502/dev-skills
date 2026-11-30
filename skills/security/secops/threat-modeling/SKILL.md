---
name: threat-modeling
description: >-
  Sketch a lightweight threat model for a feature: assets, actors, trust
  boundaries, and the controls for each threat. Use when designing a new
  feature that handles sensitive data, adds an external integration, or changes
  who can reach what.
license: MIT
metadata:
  practices: [STRIDE, data flow diagrams]
  reason: >-
    Security bugs that come from design cannot be fixed by review alone.
    A short model before building is cheaper than a redesign after an incident.
  reason_ja: >-
    設計から来るセキュリティバグはレビューだけでは直せない。作る前の短いモデルは、インシデント後の再設計より安い。
  relates_to:
    - name: architecture-decision
      because: Controls chosen in the model are decisions to record.
    - name: access-control
      because: The model names which actors may reach which objects.
---

# Threat modeling

Keep it to one page. The aim is decisions, not a document.

## Steps

1. Draw the data flow: actors, processes, data stores, and external services. Mark each trust boundary a request crosses.
2. List assets worth protecting: personal data, credentials, money, availability.
3. For each boundary, walk STRIDE: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege. Note only threats that apply.
4. For each threat, name the control (authentication, authorization, validation, encryption, rate limit, audit log) and where it lives.
5. Mark threats you accept and why.
6. Turn missing controls into tasks or test cases.

## Done when

Every trust boundary has a named control or an explicit acceptance, and missing controls are tracked as work.
