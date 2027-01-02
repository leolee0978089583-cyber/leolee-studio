# How leolee.studio is built

The website is the files in the main folder. One script writes the pages, so change things here and rebuild. Don't edit the pages by hand.

```
node _source/build.mjs                      # rebuilds the site
node _source/build.mjs --preview <folder>   # writes a copy to look at first
node _source/build.mjs --preview <folder> --only-frozen   # only the frozen desserts, for the Gelato Studio project
```

Run it from the main folder. Needs Node 18 or newer, nothing else.

| File | What it holds | Who keeps it |
|---|---|---|
| `recipes/recipes.mjs` | Cooked dishes, except frozen desserts | R&D Kitchen project |
| `drafts/drafts.mjs` | Recipes not cooked yet | R&D Kitchen project |
| `frozen/recipes.mjs`, `frozen/drafts.mjs` | Frozen desserts, made and not made yet | Gelato Studio project |
| `tips.mjs` | The Kitchen tips page. A tip’s third part is extra words for its search box, never shown. The search itself is `tips.js` | R&D Kitchen project |
| `search.mjs` | Style words, other names for ingredients, and the shortcuts under the search box | R&D Kitchen project |
| `menu.mjs` | The line under each title: main ingredient first, two to four names, one line on a small phone. A frozen dessert can carry its own instead, as `menu:'milk · vanilla'` in its recipe | R&D Kitchen project |
| `inspiration.mjs` | Opens under the title. `inspiration`: where the idea came from, one or two sentences. Only what Leo said, never a guess. A dish without one is fine. `enjoy`: what to pay attention to when you eat it. Every dish with notes in its sketch has one. A frozen dessert carries its own, as `insp` and `enjoy` | R&D Kitchen project |
| `next.mjs` | The next cook of a dish, as a full recipe page of its own, like `bonito-crudo-next.html`. It copies the dish and lists only the changes | R&D Kitchen project |
| `balance.mjs` | The note behind every name in the sketch. `B`: main characters, what each one does for the dish. `SUPPORT`: secondary things, which can be there for the look. `AT`: which note a sketch name opens, when the words differ. The build stops if a name has no note. No amounts. Never invent how it tasted. A frozen dessert carries its own, as `balance` and `support` | R&D Kitchen project |
| `build.mjs`, `../site.css`, `../recipe.js`, `../search.js`, `../tips.js` | Page design, shared by everything. “How to use this page” is `how` in `build.mjs`. When a tool on the page changes, change its line there too | R&D Kitchen project |
| `painter/` | The scripts that draw the plates | shared |
| `og.py` | Makes the picture for shared links | shared |

## Everything a new dish needs

1. The recipe itself, in `recipes.mjs` or `drafts.mjs`, with `al` (the allergens).
2. Its collection: the list `C` in `build.mjs`.
3. Style words in `search.mjs`.
4. A menu line in `menu.mjs`.
5. A picture with names on it (`L`), and a note for every name in `balance.mjs`. Not for basics like oils, pickles and stocks.
6. “What to enjoy” in `inspiration.mjs`, and an inspiration line if Leo said where the idea came from.
7. The link picture: `python3 _source/og.py dish-id`.

The build stops when 1 to 4 are missing, when a name has no note, or when a dish with notes doesn't say what to enjoy. It can't tell that a new dish has no notes at all, so check that yourself.

## One format for every recipe

Cooked dishes and drafts use the same format and the same page. A draft only differs in the "Not cooked yet" tag, the date, and "What to watch" at the bottom, where a cooked dish has "Next cook".

- **Steps** are `["Short title","one bullet","another bullet"]`. Always bullets, never a paragraph. One action per bullet.
- `{12}` rescales with servings, in the method too. `*text*` is bold. `[600|10 min]` is a timer in seconds.
- A range gets its lower number as the timer: `[480|8–10 min]`.
- Write every weight as `g` and every temperature as `°C`, with a space before the unit. The g, °C / oz, °F switch on the page converts them everywhere: ingredients, steps, Purpose and Tips, safety line, next time. Anything under 1 g stays in g. cm, L and minutes don't change. Always write the unit: "stop at 74" can't be converted, "stop at 74 °C" can.
- `unit:['loaf','loaves']` replaces "servings". `fixed:1` hides the servings buttons when a recipe can't be rescaled.
- `N` holds the Purpose and Tips lines by step number: `N:{1:['purpose','tip'],4:['purpose only'],9:[null,'tip only']}`. One short sentence each. No real reason or risk, no line.
- Two steps in one recipe can't share a title, because notes are saved under it.
- `al` is the "Contains" line at the bottom of the page. Every dish needs one, and the build stops without it. Safety warnings stay in `warn`, at the top.
- `story` is the reasons, `next` is what to change or watch for. Its amounts don't follow the servings. When there are grams in it, the page adds a line that says how many servings they're for. Ideas for the next cook never get a number. The number is given once the dish is cooked.
- `changed:1` shows "v1, changed since I cooked it", for a page that holds a recipe he hasn't cooked that way. `how:'...'` puts other words there.

**Add a draft:** copy one in `drafts/drafts.mjs`, set `draft:'31 December 2026'`, and rebuild. A picture is optional: put `dish-id.webp` in the main folder and the page shows it. 

**Collections:** the list `C` in `build.mjs` holds each collection's cooked dishes and its drafts. Every dish has to be in one, or the build stops. The tiles on the All recipes page filter both lists. A collection with no cooked dish yet still gets a tile, which counts its drafts, as long as the picture named for it exists. From eight collections on, the tiles sit in two rows on a computer.

**Homepage:** the list `FRONT` in `build.mjs` holds its seven dishes, the big one first. Cooked dishes only. Everything else, with the search, the collections and "Not cooked yet", is on `recipes.html`. Old links such as `index.html#drafts` still get there.

**Visitor counter:** paste the counter's one line of code into `COUNTER` in `build.mjs`. It goes on every page, and the footer then says that the site counts visits.

**Search:** titles, collections and ingredient names are searched by themselves. Every new dish also needs one line of style words in `search.mjs` (Japanese, soup, sous vide), or the build stops. Never add a diet or an allergen there, because people could rely on it.

**Cooked it:** move the object to `recipes/recipes.mjs`, swap `draft` for `ver:'v1'`, `cooked` and `times:1`, and move its id from the drafts to the cooked dishes of its collection in `build.mjs`. The page keeps its address. A cooked dish needs its picture.

**Cooked it again:** set `ver` to the next whole number, `cooked` to the new date, and `times` up by one. Take out `changed:1` and any `how`. Change the amounts and steps to what was really cooked, then write a new `next`.

**The next cook of a dish:** add an entry in `next.mjs` under the dish's id. Only for a plan with a direction and amounts. "If it's too salty" fixes stay as lines in `next`. It starts with `goal:['the problem last time','the goal this time, and why']`, or the build stops. One or two short sentences each, only from what Leo said about the last cook. Both show under the title and go in the notes file. The entry holds only what changes, so a fix to the dish reaches its next cook too. If a line it replaces isn't there any more, the build stops and says which. The page is in no list: the dish's Next cook links to it with "Cook the next one", and it links back. It uses the dish's drawing with no names on it. A dish with such a page has no "I made the changes" box, because the next cook has its own notes.

**Cooked the next one:** put what was really cooked into the dish in `recipes.mjs`, give it the next whole number, and take its entry out of `next.mjs`. Delete the old `-next.html` by hand, unless there's a new plan.

**Renamed or removed a dish:** delete its old page, picture and `og-` picture by hand.

**Garnishes** are at the end of `recipes/recipes.mjs`, in the same format. A dish that uses one links to it instead of repeating it.

**Sauces and stocks** have their own collection. Drafts are at the end of `drafts/drafts.mjs`. Cooked ones go to `recipes/recipes.mjs`. Dishes link to them too, like garnishes. A link inside an ingredient name works in every list.

**Someone else’s recipe:** write it in our own words, and link the original page and video under "Where it came from". Naming someone isn't enough, the name is the link.

**Search engines:** the build writes `sitemap.xml` and `robots.txt`, and puts a labeled copy of the recipe in every cooked page. Nothing to do by hand.

**Pictures:** put `dish-id.webp` in the main folder, 1300 wide with a clear background (the drawing scripts save it as `out/y-dish-id.webp`, so rename it), then run `python3 _source/og.py dish-id` for the link picture. Label positions count the picture as 1500 wide.

**Plate labels** sit on the paper, never on the plate. `vb:[x,y,width,height]` adds paper around the picture, for example `vb:[-140,-40,1800,1260]`. Each label in `L` is `['word',x,y,tilt, arrow start x,y, arrow tip x,y]`. Add `'end'` when x is the right edge of the word, then `[x,y]` to bend the arrow yourself. Copy the NY strip.

**Check the pages:** `python3 _source/check.py .` or, for one page, `python3 _source/check.py . ny-strip`. With no page named, it also checks the homepage (`index`), all recipes (`recipes`) and the tips page (`tips`). It opens them at four sizes and tests that the top bar stays when you scroll, that no title runs into its picture, that the front dishes sit in two rows of three, in line, on one laptop screen, and then labels, links, sketch notes, Inspiration, How to use this page, Copy recipe, both searches, notes, timers, the units switch, the notes file, blank ingredient names, stray brackets, and amounts stuck to the next word. It takes about 15 minutes. To go faster, name the pages and run a few parts side by side, each with its own port: `PORT=8141 python3 _source/check.py . ny-strip donburi`. Needs Python with playwright, and Chrome.

**Before pushing:** `git pull` first, look at the preview on a phone and a computer, and get Leo's yes. Pushing to `main` puts it live in about a minute. Never delete `CNAME`; it connects the domain. Everything in this folder is public, so no addresses or private notes.

**The real photo** sits at the end of a cooked dish’s page. Save it as `photo-<id>.jpg` in the main folder, cropped to the plate, 1100 px at most, with all hidden data (place, time, phone) removed. Then add `photo:[width,height,'caption','what it shows']` to the recipe. If the plate shows something the recipe doesn’t, the caption says so. The next cook page leaves the photo out by itself.

**Notes file:** readers write notes on each step and at the end, then send or download a .md file. It holds the whole recipe in the servings and units on the page, with every note under its step as “My note”, then the tasting notes. The top says the date, servings, units, the version of the page and whether the Next cook changes were made. If that box is ticked, the changes are listed too. “Copy notes” gives only the notes, short enough for a message. The servings are saved with the notes, so a reload can’t change the amounts in the file. That file is how a cook gets into the dish sheet.

In `painter/`, `scenes10.py`, `scenes9.py`, `scenes8.py`, `scenes7.py`, `scenes6.py`, `scenes5.py`, `scenes4.py` and `scenes3.py` draw plates with no photo, `photos2.py` traces the soup and the matcha from photos, and `photos3.py` the matcha tree cookie. `whole.py` finished the pizzetta that its photo had cut off. `scenes13.py` draws the steak tartare and the gold bar squash salad, with the help of `scenes11.py`: run `python3 scenes13.py C`, and they land in `out/`. Only those two have the clearer middle. The miso black cod is its old drawing set on the same plate (2 January 2027), with nothing redrawn. The other drawings stay as they are, so never redraw them as part of another job. The other scripts are the shared pastel tools. They need Python with opencv, numpy, scipy and pillow. Set the photo and output folders at the top of `painter/sk.py`. The photos aren't in this repository.
