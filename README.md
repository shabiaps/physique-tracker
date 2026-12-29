# Physique tracker

Meal, workout and weight tracker for the phone. One static page with no build step; logs stay in the browser on the device.

## Install on iPhone

1. Open the site in Safari.
2. Tap Share, then Add to Home Screen.
3. Open it from the new icon.

Copy a backup from the Settings tab now and then. Deleting the app deletes its data.

## Updating

Change `index.html` and push. Raise the version in `sw.js` when an icon or the manifest changes.

## Credits

Ingredient lists and most of `foods.json` come from the [Indian Nutrient Databank](https://github.com/lindsayjaacks/Indian-Nutrient-Databank-INDB-) (Vijayakumar et al., 2024, Current Developments in Nutrition 8(7):103790), described by its authors as open access; the article is CC BY 4.0. Changes: names shortened, implausible rows removed (deep-fried dishes that count all the frying oil), oversized servings shown per 100 g, and about 110 common foods added with typical reference values.
