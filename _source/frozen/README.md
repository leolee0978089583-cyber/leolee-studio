# Frozen desserts

This folder belongs to the Gelato Studio project. Nothing else in the repository needs to change to add a dessert.

- **Made it:** add an object to `recipes.mjs`. The Frozen collection appears on the homepage with the first one.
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
 facts:[['Day before','cook and chill the base'],['On the day','about 40 min']],
 alt:'a plain description of the picture',
 L:[['label',100,120,-4,300,150,520,420]], // text, x, y, tilt, arrow start x y, arrow tip x y; picture counted as 1500 wide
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

`N:{1:['why the step matters','the one thing to watch']}` adds Purpose and Tips by step number. Leave it out if there's nothing real to say.

`{500}` rescales with servings, `*text*` is bold, `[600|10 min]` is a timer in seconds. Steps are always bullets. `../README.md` has the rest of the format.

## What stays the same as the rest of the site

- For serious home cooks, not food scientists. No tables of freezing point, sweetness or solids. Those belong in the full version. Say what each odd ingredient does in a few plain words.
- g and °C. The page converts to oz and °F by itself. Never guess a number; write "not written down".
- Pastel drawing on toned paper, handwriting only for dish titles and picture labels. The labels name the main ingredients.
