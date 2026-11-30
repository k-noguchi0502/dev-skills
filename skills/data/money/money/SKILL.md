---
name: money
description: >-
  Store an amount as a minor unit plus an ISO currency, and round once with a
  named rule. Use when adding a price, a balance, a tax, a fee, or a currency
  conversion, or when the user mentions money, decimals, or rounding.
license: MIT
metadata:
  practices: [minor currency units, ISO 4217]
  reason: >-
    Binary floating point cannot represent most decimal amounts. A missing
    currency or a second rounding changes what the customer was charged.
  reason_ja: >-
    二進浮動小数は、ほとんどの十進金額を正確に表せない。通貨が無い、または二度丸めると、請求した金額が変わる。
  relates_to:
    - name: schema-indexing
      because: The column has to be an integer minor unit or a decimal type, not a float.
    - name: api-contract
      because: Amount and currency are separate fields, and a float in JSON is not an amount.
    - name: internationalization
      because: Display formats the amount for the reader's locale. Storage does not.
---

# Money

## Steps

1. Store the amount as an integer of the currency's minor unit, or as a decimal type. Do not use a binary float for money.
2. Store the currency as an ISO 4217 code beside the amount. Do not infer the currency from the locale or from a symbol.
3. Round once, at the boundary the business named, with one mode (for example half away from zero, or half to even). Do not round an intermediate float and then round again.
4. Add and compare only amounts of the same currency. A conversion names the rate, where it came from, and when it was taken.
5. An API sends `amount` and `currency` as separate fields. A decimal string is acceptable. A JSON number that is a binary float is not.
6. A zero-decimal currency (such as JPY) and a three-decimal currency (such as KWD) use that currency's minor unit, not a hardcoded two digits.

## Done when

No money value is a binary float, every amount has a currency, and the code rounds once under a named rule.
