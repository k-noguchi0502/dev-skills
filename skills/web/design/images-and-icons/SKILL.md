---
name: images-and-icons
description: >-
  Add images and icons with a text alternative, a reserved box, and a file
  sized to the slot. Use when adding img, svg, video, or icons, or when the
  user mentions alt text, srcset, or icon buttons.
license: MIT
metadata:
  practices: [accessible images, responsive images]
  reason: >-
    Images and icons are content. Without a text alternative, a reserved box,
    and a size that matches the slot, they fail accessibility and shift the page.
  reason_ja: >-
    画像とアイコンは内容である。代替テキスト、確保された枠、枠に合う寸法がないと、アクセシビリティを欠き、ページをずらす。
  relates_to:
    - name: accessibility
      because: The name of an image or an icon button is an accessibility check, not a caption afterthought.
    - name: web-performance
      because: An unsized, oversized image is the usual LCP and CLS regression.
    - name: design-tokens
      because: An icon follows the text color of the theme instead of a baked-in fill.
---

# Images and icons

## Steps

1. A meaningful image has an `alt` that states the content, not "image of" and not a filename. A decorative image has `alt=""` and is not the only content of a link or button.
2. An icon button has a visible or accessible name. A decorative icon next to a text label is hidden from assistive tech.
3. Icons use `currentColor` so they follow the text color and the theme. Do not add an icon font, or a second icon set, if the project uses inline SVG.
4. Reserve the box with width and height or `aspect-ratio` before the file loads.
5. A photo uses `srcset` and `sizes`, or the project's image component, so a small slot does not download the full asset. Use a modern format the pipeline already emits.
6. Do not put a sentence in a raster image. Text stays HTML.
7. Video with speech has captions. Nothing autoplays with sound. The poster or the box reserves the space.
8. Artwork that disappears on the other theme gets a token background or a second asset.

## Done when

Every new image has a correct text alternative and a reserved box, and the downloaded size matches the slot.
