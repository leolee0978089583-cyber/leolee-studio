# How leolee.studio is built

The website is the files in the main folder. One script writes the pages, so change things here and rebuild. Don't edit the pages by hand.

```
node _source/build.mjs                      # rebuilds the site
node _source/build.mjs --preview <folder>   # writes a copy to look at first
```

Run it from the main folder. Needs Node 18 or newer, nothing else.

| File | What it holds | Who keeps it |
|---|---|---|
| `recipes/recipes.mjs` | Cooked dishes, except frozen desserts | R&D Kitchen project |
| `drafts/drafts.mjs` | Recipes not cooked yet | R&D Kitchen project |
| `frozen/recipes.mjs`, `frozen/drafts.mjs` | Frozen desserts, made and not made yet | Gelato Studio project |
| `build.mjs`, `../site.css`, `../recipe.js` | Page design, shared by everything | R&D Kitchen project |
| `painter/` | The scripts that draw the plates | shared |
| `og.py` | Makes the picture for shared links | shared |

## One format for every recipe

Cooked dishes and drafts use the same format and the same page. A draft only differs in the "Not cooked yet" tag, the date, and "What to watch in v1" at the bottom.

- **Steps** are `["Short title","one bullet","another bullet"]`. Always bullets, never a paragraph. One action per bullet.
- `{12}` rescales with servings, in the method too. `*text*` is bold. `[600|10 min]` is a timer in seconds.
- A range gets its lower number as the timer: `[480|8–10 min]`.
- `unit:['loaf','loaves']` replaces "servings". `fixed:1` hides the servings buttons when a recipe can't be rescaled.
- `story` is the reasons, `next` is what to change or watch for.

**Add a draft:** copy one in `drafts/drafts.mjs`, set `draft:'31 December 2026'`, and rebuild. A picture is optional: put `dish-id.webp` in the main folder and the page shows it. When every draft has a picture, the homepage list turns into picture cards.

**Cooked it:** move the object to `recipes/recipes.mjs`, swap `draft` for `ver:'v1'`, `cooked` and `times:1`, and add its id to a collection in `build.mjs`. The page keeps its address. A cooked dish needs its picture.

**Renamed or removed a dish:** delete its old page by hand.

**Pictures:** put `dish-id.webp` in the main folder, 1300 wide with a clear background, then run `python3 _source/og.py dish-id` for the link picture. Label positions count the picture as 1500 wide.

**Before pushing:** `git pull` first, look at the preview on a phone and a computer, and get Leo's yes. Pushing to `main` puts it live in about a minute. Never delete `CNAME`; it connects the domain. Everything in this folder is public, so no photos, addresses or private notes.

The drawing scripts need Python with opencv, numpy, scipy and pillow. Set the photo and output folders at the top of `painter/sk.py`. The photos aren't in this repository.
