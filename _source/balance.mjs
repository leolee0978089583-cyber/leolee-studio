// "Flavor balance", opens under the title: the main ingredients and the one job each does in the bite (Leo's ask, 1 January 2027).
// Three to six lines, short and plain. Name | job. From the notes: lead, structure, counterpoint and Why.
// Say what an ingredient is there to do. Never invent how it tasted. If something didn't work, say that.
// Basics with one or two ingredients (oils, pickles, stocks) don't need one.
const B={
'ny-strip':`NY strip|The lead, with a hard crust. Mild this time, so it leaned on the sauce.
Red wine and demi-glace|Deep and savory, like more of the crust.
Raspberry gel|Sharp and a little sweet. It cuts the fat and the butter.
Chanterelles and pearl onions|One earthy, one sweet and charred.
Basil oil|A green smell, right at the end.`,
'beurre-blanc':`NY strip|Rich and salty, with a hard crust.
Dashi and sake|The savory side, where a French sauce has white wine.
Butter and cream|Round and soft. They carry the dashi.
Rice vinegar|Keeps the butter from feeling heavy.
Shallot and pomegranate|A sharp, crunchy bite. The pomegranate didn’t fit, so next time it’s daikon.`,
'tartare':`Beef fillet|Soft and mild, so the small things around it show.
Egg yolk and Dijon|Creamy, with a little heat.
Anchovy|Salt and depth. Nothing is browned here, so it does the job of a crust.
Cornichon and capers|Sour and crunchy, against the soft beef.
Balsamic|Sour and sweet at once.
Lemon zest|Only its smell, at the very end.`,
'pizzetta':`Danbing|Thin and crisp. It holds everything.
Parmigiano and prosciutto|All the salt and savory it needs.
Cherry tomatoes|Juicy, and left unsalted. They give you a break from the ham.
Balsamic|Small sweet and sour dots.`,
'sicilian-coffee':`Coffee|Roasted and a little bitter.
Lemon|Sour and bright, against the roast.
Honey|Brings the bitter and the sour together.
Salt|You don’t taste it. It makes the coffee less bitter.`,
'matcha-latte':`Matcha|Grassy and a little bitter. Strong, so the milk doesn’t hide it.
Milk|Soft and creamy. Too much and the tea disappears.
Honey|Just sweet enough for the bitter edge.
Salt|A pinch, to round it off.`,
'rice-pudding':`Granny Smith|Sour, and it still has some bite.
Cinnamon|Warm, in the rice and in the apple.
Custard and rice|Cold, soft and creamy.
Lemon and yogurt|Keep it from getting too sweet.
Milk crumb|Crisp and toasty. It’s the pie crust.`,
'piped-butter-cookies':`Cultured butter|Most of the flavor, with a little tang.
Salt|Keeps the sugar in check.
Browned ridges|Toasty and crisp, around a short, sandy middle.`,
'sake-clam-soup':`Clams|Sweet and salty. They make the broth themselves.
Kombu|Savory under the clams, without a second fish taste.
Sake|A light acid. That’s enough, because there’s no fat.
Ginger|Twice. Warm slices in the pot, sharp raw threads on top.
Scallion|Something green and fresh.`,
'salmon-ochazuke':`Salmon|Fatty. Torched on top, cool underneath.
Green tea|Light and a little bitter. It cleans up after the fish.
Kombu and katsuobushi|Savory. The first time it buried the tea, so now there’s less.
Umeboshi|Sour and salty, for the fat. The only acid in the bowl.
Wasabi|A clean heat that doesn’t stay.`,
'wagyu-two-ways':`Wagyu|Rich and soft. It needs very little.
Pepper and thyme|Warm and woody, so the beef still leads.
Shallot in Cabernet vinegar|Sharp, to cut the fat.
A Cabernet to drink|The same grape as the vinegar. Its tannin clears the fat between bites.`,
'reverse-sear-ribeye':`Ribeye|Fat, and a hard crust.
Red wine|Deep and a little bitter.
Soy sauce|Salt and depth, where you’d use stock.
Shallot and butter|Sweet and round. They soften the wine.
Cabernet vinegar|In last, so the sauce stays bright.
Still missing|Something fresh or crisp on top. That’s the next cook.`,
'mulled-zinfandel':`Zinfandel|Ripe, dark fruit.
Cinnamon, clove and star anise|Warm, and they make it seem sweeter.
Orange and lemon|The acid that keeps it fresh.
Honey|Only enough to round it off.
Fresh apple|Crisp and sour, in the cup.`,
'apple-oatmeal-cookies':`Brown butter and toasted oats|Nutty and warm.
Dark brown sugar|Tastes of caramel, and keeps them chewy.
Apple|Cooked down, and dried. Still quieter than I want.
Lemon|A little acid against all that sugar.
Walnuts and flaky salt|Crunch, and salt you can taste.`,
'octopus':`Octopus|Sweet and charred outside, soft inside.
Garlic oil|Nutty and rich. It carries the lemon.
Tomato and white wine|The acid that can take the heat.
Lemon|The fresh acid. It goes on at the plate.
Garlic crisps and pine nuts|The crunch.`,
'squash-salad':`Gold bar squash|Sweet, with some char.
Meyer lemon|A soft acid, so it doesn’t bury the squash.
Green olive oil|Peppery and a little bitter.
Mint|Cool and fresh. Most of it goes on last.
Pine nuts and Parmigiano|Soft crunch, and a little salt.`,
'fried-chicken':`Chicken|Seasoned all the way through, with garlic and white pepper.
Sweet potato crust|Rough and crunchy.
Basil|Raw and fresh, against the frying.
Lemon zest|All the smell, and no juice to soften the crust.
Anchovy mayo|Salty and sharp. The one rich part.`,
'miso-black-cod':`Black cod|Fatty and silky, so it can take a strong marinade.
White miso|The salt and the depth.
Sugar and mirin|They balance the miso. I forgot the sugar once, and it was far too salty.
Torched edges|A little bitter, against the sweet glaze.
Lemon|On the side, for a fresh end.`,
'seafood-pasta':`Mussels, shrimp and squid|Sweet, and each with its own bite.
Shrimp shells|In the oil, then ground to a powder. They deepen the sauce.
White wine|The acid under the butter.
Butter|Ties it together. Less of it next time.
Lemon, parsley and garlic crumbs|Fresh and crunchy, on top.`,
'bonito-crudo':`Bonito|Rich, with a smoky, charred skin.
Soy|The salt. It goes on while the fish is hot.
Tomato water ponzu|Cold and light, under the fish. I couldn’t taste the tomato this time. The soy probably covered it.
Apple|Crisp and sour, between the slices.
Lime zest and shallot|Small, but without them the bonito feels heavy.`,
'donburi':`Ribeye cap|Fatty and charred.
Red wine, soy and garlic|Thin on purpose, so it sinks into the rice.
Egg yolk|Rich and soft. It coats everything.
Raw shallot|Sharp with vinegar. It cuts the beef and the egg.
Garlic crisps|The crunch.`,
'golden-soup':`Chicken feet and trotter|They make it thick.
Jinhua ham and dried scallop|The salt and the depth.
Jujube and goji|Gently sweet.
White pepper|Warm, against all that richness.
Still missing|Something sharp. Next time, a ginger-scallion dip on the side.`,
'creme-brulee':`Custard|Cold, soft and rich.
Vanilla|Warm and sweet.
Burnt sugar|Bitter and hard, against the soft cream.
Salt|A little, so it isn’t only sweet.`,
'akadashi-bordelaise':`Saikyo miso|Sweet and mild. It was meant to lead, but nothing did.
Merlot and shallot|The acid, and the French side.
Yanagi mushrooms|Earthy, and browned in butter.
Pine nuts|Crunch and a little fat.
What was missing|One clear lead, and something green. That became the maitake akadashi.`,
'soy-pan-sauce':`Red wine|Deep and a little bitter.
Soy sauce|Salt and depth, where you’d use stock.
Shallot and butter|Sweet and round.
Cabernet vinegar|In last, so it stays bright.`,
'goat-cheese-danbing':`Goat cheese|Cold, creamy and tangy.
Egg and danbing|Warm and crisp, around it.
Tomato|Juicy and sour.
Arugula|Peppery and a little bitter.
Ketchup|Sweet, on the side. You choose how much.`,
'koji-calamari':`Squid|Sweet, with a hard char.
Shio koji|Salt and depth. It goes into the squid before the pan.
Green onion and shiso oil|Green and fresh. It’s also the fat.
Ponzu and seared lemon|The acid.
Crisp tentacles|The crunch.`,
'beef-tendon-oden':`Beef tendon|Soft and sticky. It gives the broth its body.
Dashi, soy and mirin|Savory, and a little sweet.
Daikon|Clean and juicy, between richer bites.
Green apple|Sour and crisp, at the end.
Rice vinegar|A little, so the broth doesn’t feel heavy.`,
'beef-wellington':`Tenderloin|Soft and mild.
Shiitake and maitake|Cooked dry and dark, for depth.
Prosciutto and Dijon|Salt, and a little heat.
Buckwheat and pastry|Toasted, and crisp against the beef.
Madeira sauce|Sweet, then sharp from the vinegar. Katsuobushi adds some smoke.`,
'brown-butter-banana-bread':`Banana|Ripe and sweet.
Brown butter|Nutty and warm.
Applesauce|The acid that banana doesn’t have.
Walnuts|Crunch, and a little bitter.
Cinnamon sugar|A thin, crisp top.`,
'king-salmon-confit':`King salmon|Fatty and silky, with one seared side.
Miso and ginger butter sauce|Rich and savory, with a clean heat.
Kumquat and pickled shallot|Sour, with a bitter peel. They cut the butter.
Gobo nest and salmon skin|The crisp parts.
Smoked roe|Small, salty pops of smoke.`,
'octopus-terrine':`Octopus|Firm and clean, held by its own jelly.
Roasted pepper gel|Sweet and a little smoky, with lemon in it.
Lemon mascarpone|Cool cream, for a lean slice.
Paprika oil|Warm, on a cold plate.
Puffed rice paper|The crunch.`,
'squash-pasta':`Gold bar squash|Three ways. Sweet in the sauce, charred in chunks, crisp as chips.
Meyer lemon|In last, so it stays bright.
Olive oil and Parmigiano|They give a mild squash some weight.
Toasted pine nuts|Crunch, and a toasted taste.
Mint|Cool, on top.`,
'mushroom-risotto':`Mushrooms|Twice. A pale stock for depth, browned slices for the roasted taste.
Cured yolk|Salty and savory. It takes the place of Parmesan.
White wine|The acid under the butter.
Asparagus|Green, with some bite.
Truffle oil|Only its smell, at the very end.`,
'rockfish-mosaic':`Rockfish|Lean and mild.
Nori|The sea, in every slice.
Butter sauce|The fat the fish doesn’t have. Vinegar and lemon keep it light.
Parsley oil|Green and fresh.
Fried gobo|Crisp, earthy and a little bitter.`,
'coconut-curry-salmon':`Salmon|Rich and silky.
Coconut milk|Sweet and round.
Curry and ginger|Warm. They keep the coconut from being only sweet.
Wine and lemon|Two acids, because there are two rich things.
Cauliflower, carrot and turnip|Still with some bite.`,
'maitake-akadashi':`Maitake|Dark and earthy, with crisp edges. It leads.
Red miso|Salty and a little bitter.
Merlot and shallot|Sour, then sweet.
Basil oil|The green note the first version didn’t have.`,
'toasted-rice-pudding':`Rice and milk|Lightly salted, and good on their own.
Nutmeg|Makes the milk taste richer.
Warm apple|Sour and soft, on cold pudding.
Yogurt and honey|A little fresh, a little sweet. Not enough to hide the rice.
Walnuts|Toasted, for the crunch.`,
'peppercorn-sauce':`Black and green pepper|Black for the heat. Green is milder and fresher.
Demi-glace|The savory part.
Cream|Softens the pepper.
Cognac|Warm, and it lifts the pan.
Lemon|At the end, so it doesn’t feel heavy.`,
'red-wine-sauce':`Red wine|Dark and deep.
Ruby port|Sweet, against the vinegar.
Vinegar|In early. It cuts a rich steak.
Demi-glace and butter|Body and shine.
Tarragon|A fresh, green end.`,
};
export const balance=Object.fromEntries(Object.entries(B).map(([k,v])=>[k,v.split('\n').map(l=>l.split('|'))]));
