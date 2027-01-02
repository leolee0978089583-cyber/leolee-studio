# Frozen desserts

This folder belongs to the Gelato Studio project. Nothing else in the repository needs to change to add a dessert.

- **Made it:** add an object to `recipes.mjs`. The Frozen collection appears on the All recipes page with the first one.
- **Not made yet:** add the same kind of object to `drafts.mjs`, with `draft:'31 December 2026'` in place of `ver`, `cooked` and `times`. Draw a picture for it too. Without one, its card and the Frozen tile are blank. It joins the "Not cooked yet" list, marked Frozen.
- **Made one that was a draft:** move its object from `drafts.mjs` to `recipes.mjs`.

## One dessert in recipes.mjs

```js
export const recipes=[
{id:'example-gelato',            // file name, lower case; also example-gelato.webp and og-example-gelato.jpg
 title:'Example gelato',
 base:4,                         // servings the amounts are for (1-6)
 ver:'v1',cooked:'January 2027', // v1 is the first one that got made
 times:1,count:7,                // times made, number of ingredients
 time:'40 min, plus a night in the fridge',
 yours:1,                        // drawn from Leo's photo; leave out if there is no photo yet
 sub:'One or two sentences: what it is and what makes it good.',
 menu:'milk · honey · sea salt',  // the line under the title: main ingredient first, two to four names, all in the recipe
 insp:'Where the idea came from, in one or two sentences.', // only what Leo said, never a guess; leave it out if he didn't
 enjoy:'What to pay attention to when you eat it, in one to three short sentences.',
 balance:[['Milk','The main character. What it tastes like. What it does for the rest.'],['Honey','Two to four sentences.'],['Sea salt','Two to four sentences.']],
 support:[['Mint','One to three sentences. Being there for the color is a fine reason.']], // leave it out if there is none
 facts:[['Day before','cook and chill the base'],['On the day','about 40 min']],
 alt:'a plain description of the picture',
 L:[['honey',100,120,-4,300,150,520,420],['mint',1100,120,-4,1090,150,900,420]], // text, x, y, tilt, arrow start x y, arrow tip x y; picture counted as 1500 wide
 al:'Milk.',                     // required: the allergens, or the builder stops. 'None of the major allergens.' if there are none
 warn:'',                        // only for a real hazard, like raw egg or alcohol
 note:'',                        // anything not certain
 I:[["Base",["Whole milk","{500} g"],["Sugar","{90} g"]]],
 S:[["The day before",["Cook the base","Warm {500} g milk with {90} g sugar to *85 °C*, [600|10 min]."]]],
 story:[['Where it came from','...'],['What went wrong','...'],['What I learned','...']],
 lead:'One line on what comes next.',
 next:[['Direction','What to change, and why.']]},
];
```

**Notes in the sketch.** Tap a name in the sketch and its note opens, so every name in `L` needs one in `balance` or `support`, with the same word in it. Main characters go in `balance`, three to six of them, the lead first. A main character with no name in the sketch shows up after “Not in the sketch:”. A supporting one needs its name in the sketch, or the build stops. No amounts, and never invent how it tasted. A dessert with notes also needs `enjoy`, or the build stops.

`N:{1:['why the step matters','the one thing to watch']}` adds Purpose and Tips by step number. Leave it out if there's nothing real to say.

`{500}` rescales with servings, `*text*` is bold, `[600|10 min]` is a timer in seconds. Steps are always bullets. `../README.md` has the rest of the format.

## What stays the same as the rest of the site

- For serious home cooks, not food scientists. No tables of freezing point, sweetness or solids. Those belong in the full version. Say what each odd ingredient does in a few plain words.
- g and °C. The page converts to oz and °F by itself. Never guess a number; write "not written down".
- Pastel drawing on toned paper, handwriting only for dish titles and picture labels. The labels name the main ingredients.
