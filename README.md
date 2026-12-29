# Physique tracker

Meal, workout and weight tracker for the phone. One static page with no build step; logs stay in the browser on the device.

## Install on iPhone

1. Open the site in Safari.
2. Tap Share, then Add to Home Screen.
3. Open it from the new icon.

Copy a backup from the Settings tab now and then. Deleting the app deletes its data.

## Updating

Change `index.html` and push. Raise the version in `sw.js` when an icon or the manifest changes.

Exercise tiers and their reasons live in `tools/tiers.py`. After changing them, or adding exercises, run `python3 tools/tiers.py` and raise the `tiers.json` version in `index.html` and `sw.js`.

## Credits

Ingredient lists and most of `foods.json` come from the [Indian Nutrient Databank](https://github.com/lindsayjaacks/Indian-Nutrient-Databank-INDB-) (Vijayakumar et al., 2024, Current Developments in Nutrition 8(7):103790), described by its authors as open access; the article is CC BY 4.0. Changes: names shortened, implausible rows removed (deep-fried dishes that count all the frying oil), oversized servings shown per 100 g, and about 160 common foods added with typical reference values.

Exercise drawings in `ex/` (numbered files) and the steps in `exercises.json` are from [Everkinetic](https://github.com/everkinetic/data) by Greg Priday, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: resized, converted to WebP, names tidied. The adapted drawings and steps stay under the same licence. Extra exercise names come from [free-exercise-db](https://github.com/yuhonas/free-exercise-db) (Unlicense); its photos are not used because their origin is unclear.

The drawings named `ex/d-*` were made for this app by `tools/draw/`, which poses a line-drawn figure for each exercise. They follow the look of the Everkinetic set but contain none of it. To change one, edit its pose in `tools/draw/moves.py` and run `python3 tools/draw/render.py` (needs numpy and Pillow).
