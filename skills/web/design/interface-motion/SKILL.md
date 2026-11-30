---
name: interface-motion
description: >-
  Add motion that shows a change, honors reduced motion, and does not animate
  layout. Use when adding animation, transitions, or page-load effects, or when
  the user mentions motion, animation, or prefers-reduced-motion.
license: MIT
metadata:
  practices: [WCAG 2.2 motion, compositor-friendly animation]
  reason: >-
    Motion that ignores reduced-motion settings, flashes, or animates layout
    makes the interface harder to use and slower to paint. Useful motion shows what changed.
  reason_ja: >-
    低減モーションを無視し、点滅し、レイアウトを動かすモーションは、画面を使いにくくし描画を遅くする。役に立つモーションは、何が変わったかを示す。
  relates_to:
    - name: accessibility
      because: Pause, stop, and reduced motion are accessibility requirements, not polish.
    - name: web-performance
      because: Animating layout properties forces layout and paint on the interaction path.
    - name: frontend-ui
      because: A transition does not replace a state the person can see without motion.
---

# Interface motion

## Steps

1. Motion shows a change: something opened, moved, or completed. Do not animate every card on scroll or every hover.
2. Animate `transform` and `opacity`. Do not animate `width`, `height`, `top`, or `left`.
3. Durations come from the project's scale. UI feedback stays short, about 100 to 300ms. A longer move is one deliberate moment, not the default.
4. Under `prefers-reduced-motion: reduce`, decorative motion becomes an instant change. A progress indicator that is the only status may keep a simple treatment that does not flash.
5. Anything that moves, blinks, or scrolls by itself for more than five seconds has a pause or a stop (WCAG 2.2.2). Nothing flashes more than three times a second (2.3.1).
6. Honor reduced motion in CSS and in JavaScript-driven animation. A library default does not count until you have seen the setting on.

## Done when

The path still makes sense with reduced motion, no layout property is animated, and motion that plays by itself can be paused.
