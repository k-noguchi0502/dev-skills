---
name: accessibility-test
description: >-
  Lock a new control's accessible name into the test suite and cover its
  keyboard path. Use when adding UI tests, or when the user mentions axe,
  accessibility tests, or eslint-plugin-jsx-a11y.
license: MIT
metadata:
  practices: [accessibility testing]
  reason: >-
    A manual accessibility pass does not survive the next change. The suite
    needs a check that fails on a new nameless control, plus a keyboard pass the tools cannot do.
  reason_ja: >-
    手作業のアクセシビリティ確認は、次の変更まで残らない。名前のない操作を赤くする検査と、ツールができないキーボードの確認が要る。
  relates_to:
    - name: accessibility
      because: The test encodes the name, role, and keyboard checks that skill already requires.
    - name: e2e-test
      because: Role and name locators are the same ones an end-to-end journey should use.
    - name: test-design
      because: Assert the new behavior. Do not snapshot an accessibility tree that changes every week.
---

# Accessibility test

Automated tools catch missing names, some bad roles, and some contrast. They do not catch a keyboard path that skips a control, or a name that is the wrong words. Use both.

## Steps

1. Use the checker the repository already runs, such as an axe integration, a Playwright accessibility scan, or `eslint-plugin-jsx-a11y`. Do not add a second runner for one change.
2. Assert the new control's accessible name and role. Do not snapshot the accessibility tree of a page that changes often.
3. Fail on new violations in the view you changed. Do not add the violation to a baseline to go green.
4. Add one keyboard test for the new path: reach the control, operate it, and leave focus in a sensible place. Locate it by role and name.
5. Contrast and theme pairs are a measured check from the color-contrast skill. A DOM lint does not see every painted color.

## Done when

The suite fails if the new control has no name, and a keyboard test covers the new path.
