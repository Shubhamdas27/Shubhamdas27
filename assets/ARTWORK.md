# Artwork source

The visual direction follows the owner's reference, [mohanx.in](https://mohanx.in/): a cinematic anime cover, an overlapping personal avatar, italic editorial headings, restrained monochrome content, and a gently scrolling tech strip. No artwork, identity, copy, or code was copied from that site.

`cover-art.jpg` was made with the built-in image generation tool. The lossless generation is retained locally in `.preview/cover-source.png`. The JPEG is the optimized project asset. `avatar.jpg` is the owner's existing public GitHub avatar, retrieved from `https://avatars.githubusercontent.com/u/141773913?v=4&s=256`.

Generation prompt:

> Cinematic anime cover art for a minimalist developer GitHub profile. An original young adult anime swordsman with spiky black hair and a loose black jacket stands in three-quarter back view on the right, looking across distant layered mountains at an enormous burnt-orange sun. Wind-blown leaves, pine silhouettes, subtle ink grain. High quality hand-painted 2D anime background; black ink silhouettes, muted warm ivory highlights, burnt-orange sky; quiet and contemplative. An extremely wide panorama, approximately 3:1, with calm negative space on the left. No text, logos, watermark, interface elements, neon, or sci-fi palette.

The source implementation is `scripts/generate_assets.py` (Python standard library). The vector leaf motion is layered over the illustration, and the image data is embedded in each SVG for GitHub compatibility. Separate light/dark, desktop/mobile, and reduced-motion artwork is selected by the README's `<picture>` elements. Reduced-motion tech strips show every tool in a static grid.

Experience and the short testimonial excerpts come from the owner's [existing portfolio](https://shubhamdas27.vercel.app/). The public contribution calendar is fetched anonymously from GitHub by `scripts/update_activity.py`, checked against GitHub's public total, and saved in `data/activity.json`. The scheduled workflow refreshes that data and its four SVG variants daily after the branch is merged into the default branch.
