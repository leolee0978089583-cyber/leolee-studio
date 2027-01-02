// What each ingredient does in the dish. Tap its name in the sketch and its note opens (Leo's idea, 1 January 2027).
// B: the main characters. Three to six per dish, the lead first. The lead gets three or four sentences, the others two to four.
// SUPPORT: secondary things you can see in the sketch. One to three short sentences. Being there for the look is a fine reason (Leo's call).
// AT: sketch name -> note, only where the two are worded differently. Every name in a sketch must lead to a note, or the build stops.
// Notes with no name in the sketch, like a sauce, are listed under the open note as "Not in the sketch".
// Say what it tastes like, what it does for the rest, and why it's there. No amounts: they don't follow the g / oz switch.
// Never invent how a cook turned out. If something didn't work, say that.
// Basics with one or two ingredients (oils, pickles, stocks) don't need notes.
const B={
'ny-strip':`NY strip|The main character. It’s roasted low and then seared hard, so the inside is even and the outside is dark and salty. This one was milder than I wanted and leaned on the sauce. Next time I’ll buy Prime or dry-aged.
Red wine and demi-glace|Deep and savory, like more of the crust. The wine is cooked down hard, so it brings some sharpness too. Butter at the end rounds it off.
Raspberry gel|Sharp, fruity and a little sweet. It cuts the fat and the butter, and it suits the fruit in the red wine. A small spoon is enough. I used too much.
Chanterelles and pearl onions|The mushrooms are earthy and browned in beef fat, so they belong with the steak. The onions are soft and sweet, with one charred side. They’re the soft, mild part of the plate.
Basil oil|Green and fresh, on a plate that’s mostly brown and rich. A few drops around the sauce are enough. It’s the only herb here.`,
'beurre-blanc':`NY strip|The main character, with a salty, hard crust. The sauce tasted weak on its own, but strong next to the beef. So taste the two together before you add any salt.
Dashi and sake|They do the job of the white wine in a French butter sauce. The dashi is savory and a little smoky, and the sake is light and clean. Cooked down together, they give the butter something to carry.
Butter and cream|Round and soft against the crust. They stretch the dashi over the whole bite. I used much less butter than I planned, and it was enough.
Rice vinegar|The sharp part inside the sauce. Without it, this much butter feels heavy. It’s milder than wine vinegar, so the dashi still comes through.
Shallot and pomegranate|Cold, sharp and crunchy, to break up the butter. The pomegranate didn’t fit, so next time it’s daikon with the shallot.`,
'tartare':`Beef fillet|The main character, raw and cut by hand. Fillet is soft, clean and very mild, so it needs strong things around it, but only in small amounts. Cut in 3 mm cubes, it still has some bite. Next to a seared steak it can taste quiet.
Egg yolk and Dijon|The yolk coats every cube and makes lean beef feel rich. The Dijon adds a little heat. Together they hold everything in one bite.
Anchovy|Salt and depth. Nothing is browned here, so the anchovy does the work a crust would do on a steak. You shouldn’t taste fish, only more beef.
Cornichon and capers|Sour, salty and crunchy, against beef that’s soft all the way through. They’re cut very small, so you get a little in each bite. They also keep the yolk from feeling heavy.
Balsamic|Sour and sweet at once, so there’s no need for vinegar and sugar. A few drops are enough. It softens the salt of the anchovy.
Lemon zest|Only the smell, with no extra acid. It goes on last, right before you eat. It’s the one really fresh thing on the plate.`,
'pizzetta':`Danbing|The base, and the reason this isn’t just a small pizza. Fried straight from the freezer, it turns thin, blistered and crisp. It’s plain on purpose, so it can carry salty things.
Parmigiano and prosciutto|All the salt and savory in the dish. The cheese melts onto the base and holds the ham in place. The ham is only warmed, so its fat turns soft and sweet.
Cherry tomatoes|Juicy, fresh and a little sour. They’re the only thing without salt, and that’s the point. They give you a break from the ham and cheese.
Balsamic|Sweet and sour, in small dots. You don’t get it in every bite, so each one tastes a little different. It ties the tomato to the ham.`,
'sicilian-coffee':`Coffee|The main character. It’s brewed strong, because ice and lemon both thin it out. A medium roast works best, since a dark one fights with the lemon. I still want to taste more of it.
Lemon|Sour and bright, against the roast. It goes in after the ice, because heat takes its smell away.
Honey|It sits between the bitter coffee and the sour lemon and joins them. Without it, they pull in two directions. A mild honey keeps out of the way.
Salt|Only a pinch, and you shouldn’t taste it. It takes the edge off the bitterness. That leaves more room for the coffee.`,
'matcha-latte':`Matcha|The main character. Grassy, savory and a little bitter. It’s whisked strong, because milk hides tea very quickly. The bitterness is what stops this from being just sweet milk.
Milk|Cold, creamy and a little sweet by itself. It rounds off the sharp side of the tea. Too much and the matcha disappears, so next time I’ll use less.
Honey|Just sweet enough to meet the bitterness. It should soften the tea, not turn it into dessert. I’m cutting it down next time.
Salt|A tiny pinch. It rounds off the bitterness, and the milk tastes fuller. You shouldn’t notice it.`,
'rice-pudding':`Granny Smith|The main character, with the cinnamon. It’s sour and keeps some bite, so it stands up to the sugar and butter it cooks in. It goes on warm, over cold pudding. That change in temperature is half of the dish.
Cinnamon|It’s in the rice and in the apple, so the two parts taste like one dessert. It’s warm and a little woody.
Custard and rice|Cold, soft and creamy. It’s the quiet part that carries the apple. The grains are still whole, so there’s something to chew.
Lemon and yogurt|Both are there to keep it fresh. The lemon sharpens the apple, and the yogurt does the same for the custard. Too much yogurt would bury the taste of the rice.
Milk crumb|Crisp, buttery and toasted. It does the job of the pie crust. Without it, everything in the bowl would be soft.`,
'piped-butter-cookies':`Cultured butter|The main character, and most of what you taste. Cultured butter has a little tang, so it’s rich without being flat. With so few ingredients, there’s nothing to hide a dull one.
Salt|It keeps the sugar in check. It also makes the butter taste more like butter. Leave it out and the cookie is only sweet.
Browned ridges|The star tip leaves thin edges that brown first. They’re toasty and crisp, and the middle stays pale and sandy. You get both in one bite.`,
'sake-clam-soup':`Clams|The main character, and they make the broth themselves. Their juice is sweet, salty and tastes of the sea. Everything else is kept light, so it stays that way. Taste before you add any salt.
Kombu|Savory, but very quiet. It makes the clams taste deeper without adding a second fish flavor. That’s why there’s no katsuobushi.
Sake|Clean and a little sour. There’s no fat in this soup, so that’s all the acid it needs. It goes in late to keep its smell.
Ginger|It’s in there twice. The slices warm the broth from underneath. The raw threads on top are sharp and fresh, and they wake up the sweet clams.
Scallion|Green and a little sharp. It goes on right before eating, so it’s still crisp. It’s the fresh end to a soft, warm bowl.`,
'salmon-ochazuke':`Salmon|The main character. One side is torched until the fat beads, so it’s smoky on top and still soft underneath. The hot tea warms it a little more in the bowl. It’s the only rich thing here, so the rest stays light.
Green tea|Light and a little bitter. It washes the salmon fat away, so the next bite tastes as good as the first. It should be the first thing you taste in the broth.
Kombu and katsuobushi|They give the tea some depth and a little smoke. The first time I used too much katsuobushi, and it buried the tea. Now there’s less.
Umeboshi|Very sour and very salty. It cuts the fat, and it’s the only acid in the bowl. Acid dulls green tea, so it sits on the rice and not in the broth.
Wasabi|A clean heat that comes fast and leaves fast. It lifts the fatty fish without covering the tea. Grate it at the last moment.`,
'wagyu-two-ways':`Wagyu|The main character, twice. It’s soft and very rich, so a small slice is enough and it needs very little help. The sear is fast, just for a thin crust. Everything else is there to keep the second slice as good as the first.
Pepper and thyme|The quiet version. The pepper is warm and the thyme is woody, and both stay behind the beef. Eat this one first, while your mouth is fresh.
Shallot in Cabernet vinegar|The sharp version. The vinegar cuts straight through the fat, and the raw shallot adds some crunch.
A Cabernet to drink|The same grape as the vinegar, so the two match. Red wine dries your mouth a little, and rich beef softens that. Between bites, it clears the fat.`,
'reverse-sear-ribeye':`Ribeye|The main character. It has more fat than a strip, so it’s juicy and rich by itself. Roasted low and seared hard, it’s even inside with a dark crust. It can take a strong sauce.
Red wine|Deep, fruity and a little bitter. It’s cooked down first, then used to scrape up the steak pan. So the sauce tastes like the beef, not only like wine.
Soy sauce|The salt and the savory depth, where you’d normally use stock. It fits the browned bits in the pan. You shouldn’t be able to pick it out.
Shallot and butter|Sweet and round. They take the hard edge off the wine and the soy. The butter also makes the sauce cling to the meat.
Cabernet vinegar|Just a small splash, and it goes in last. It keeps the sauce bright next to all that fat. Cooked any longer, it would lose its smell.
Still missing|Something fresh or crisp on top. Everything here is soft, dark and rich. Garlic chips or chives are the next cook.`,
'mulled-zinfandel':`Zinfandel|The main character. It’s a ripe wine with a lot of dark fruit, so the spices don’t run over it. It’s only warmed, never boiled, so it still tastes like wine.
Cinnamon, clove and star anise|Warm and sweet-smelling, with very little sugar needed. They’re simmered in water first, because they need time and the wine doesn’t. Clove is the loud one, so go easy on it.
Orange and lemon|They keep it fresh. Warm wine with spice and honey gets heavy fast. The juice brings acid, and the peel on top brings the smell.
Honey|Just enough to round off the wine and the lemon. It joins the fruit and the spice. Start low, because you can always add more.
Fresh apple|Crisp and sour, in the cup. It goes in at the end, so it doesn’t turn soft and grey. It gives you something to bite between sips.`,
'apple-oatmeal-cookies':`Apple|Meant to be the main character. It’s in there twice: applesauce cooked down until it’s thick, and dried pieces to chew on. It’s still quieter than I want, because the cinnamon covers it.
Brown butter and toasted oats|Nutty and warm. This is what most of the cookie tastes like. Toasting both first makes them strong enough to stand up to the sugar.
Dark brown sugar|It tastes of caramel and keeps the middle chewy. It’s also a lot of sweetness. That’s why the lemon and salt are there.
Lemon|A little juice in the dough, and some zest. You don’t really taste lemon. It keeps the sugar from feeling flat and helps the apple.
Walnuts and flaky salt|Walnuts bring crunch and a little bitterness. The salt sits on top, so you taste it first. Both break up the sweetness.`,
'octopus':`Octopus|The main character. It’s cooked slowly until it’s soft, then seared hard on the sucker side. So it’s charred and crisp outside, and sweet and tender inside. I think some of its flavor stayed in the pot, so next time it goes in a bag.
Garlic oil|Octopus has almost no fat, so this brings it. It’s nutty and sweet from the garlic. Blended with lemon, it becomes a light sauce that clings.
Tomato and white wine|Two acids that can take the heat. The tomatoes blister and turn sweet, and the wine keeps them sharp. They cut the char and the oil.
Lemon|The fresh acid. Heat kills its smell, so it’s squeezed right before serving. It keeps the oil from feeling heavy.
Garlic crisps and pine nuts|The crunch, against soft meat and soft tomato. The garlic is savory and a little bitter. The pine nuts are sweeter and milder.`,
'squash-salad':`Gold bar squash|The main character. It’s sweet and juicy, and mild enough to get lost. So it gets a hard, fast char, which adds some bitterness and keeps the middle firm. The zucchini beside it is greener and less sweet.
Meyer lemon|Softer and sweeter than a normal lemon. It brightens the squash without burying it. The zest goes on last, for the smell.
Green olive oil|Peppery and a little bitter, so it’s more than just fat. It pushes back against the sweet squash. Too much makes the salad heavy, so I cut the oil but kept the lemon and salt.
Mint|Cool and fresh, next to the char. Some goes into the bowl, but most goes on whole at the end. Without it, the salad tastes unfinished.
Pine nuts and Parmigiano|The nuts are soft, sweet and a little crunchy. The cheese brings salt and depth. Keep both small. The second time I used twice the cheese it needed.`,
'fried-chicken':`Chicken|The main character. Garlic, white pepper, soy and lemon zest go into the meat, so it tastes of something all the way through. I made it with thigh, and it was too greasy. The recipe now uses breast, which is leaner.
Sweet potato crust|This is the Taiwanese part. The coarse starch fries into rough little nubs, much crunchier than flour. It’s fairly plain, so the basil and the mayo have room.
Basil|Raw and torn, so it’s sweet and green. It’s the fresh thing against all the frying. In Taiwan it’s fried with the chicken, but raw keeps more of its smell.
Lemon zest|All the smell of lemon, with no juice to soften the crust. It makes fried food feel lighter. It’s in the chicken and in the mayo, so it runs through the whole dish.
Anchovy mayo|Salty, sharp and creamy. Breast has almost no fat, so this is the rich part. It stays on the side, because it would soften the crust.`,
'miso-black-cod':`Black cod|The main character. It’s one of the fattiest white fish, so it stays silky and can take a strong marinade overnight. A lean fish gets salty and dry much faster. I learned that with Pacific cod.
White miso|The salt and the depth. It slowly seasons the fish overnight, so there’s no sauce to add later. It’s also a little sweet and nutty.
Sugar and mirin|They’re not only there to make it sweet. They balance the salt in the miso. I forgot the sugar once, and the fish was far too salty.
Torched edges|The sweet glaze blisters and turns a little bitter. Without that, it would taste like candy. It’s also the only firm part of a very soft dish.
Lemon|Sweet, salty and fatty all need something sour. It stays on the side, so the juice doesn’t soften the glaze. Squeeze it on as you eat.`,
'seafood-pasta':`Mussels, shrimp and squid|The main characters. The mussels are briny, the shrimp is sweet, and the squid has the most chew. They’re cooked apart, so none of them gets tough. The mussel juice then becomes the sauce.
Shrimp shells|Fried in the oil, then ground to a powder and tossed back in. They make the whole sauce taste of shrimp, not only the shrimp itself. They also bring a toasted note.
White wine|The sharp part under the butter and oil. It’s cooked down, so it’s clean and not boozy. It keeps the seafood tasting fresh.
Butter|It joins the wine, the mussel juice and the oil into one sauce. It makes everything rounder. Mine came out a little greasy, so next time I’ll use half.
Lemon, parsley and garlic crumbs|The fresh, crunchy top. The lemon and parsley lift a rich sauce. The garlic breaks up a bowl that’s mostly soft.`,
'bonito-crudo':`Bonito|The main character. It’s a dark, rich fish with a strong taste. The skin is torched until it chars, so it’s smoky outside and raw inside. It needs acid and something sharp, or it feels heavy.
Soy|The salt. The loin goes into it while it’s still hot, so the outside takes it in and the middle stays clean. It was the best move of the day.
Tomato water ponzu|Clear, cold and light. It’s meant to be savory and a little sour under the fish. I couldn’t taste the tomato this time. The soy probably covered it.
Apple|Crisp, sour and a little sweet. It sits between the slices, so soft fish and crunchy apple come in the same bite. It cleans up after the char.
Lime zest and shallot|They look like garnish, but they’re not. The zest lifts the smell, and the raw shallot is sharp. Without them, the bonito feels heavy.`,
'donburi':`Ribeye cap|The main character. It’s one of the most marbled parts of the ribeye, so it’s juicy, buttery and very beefy. A hard sear and a hot grill give it a smoky, slightly bitter edge. That char keeps all the fat from tasting flat, and everything else in the bowl is there to cut it or carry it.
Red wine, soy and garlic|The wine is deep and a little sharp, and the soy brings the salt. The sauce is thin on purpose, so it sinks into the rice in seconds. That way the plain rice tastes of beef too.
Egg yolk|Rich and soft. It runs into the sauce and makes it creamy, and it takes the edge off the salt and vinegar. Break it early, so it coats the beef.
Raw shallot|Cold, sharp and crunchy, dressed in red wine vinegar. Beef fat and egg yolk are both heavy, and this cuts through both. Take a little with every few bites.
Garlic crisps|Thin, crisp and a little bitter. Everything else in the bowl is soft, so this is the crunch. They pick up the garlic in the sauce.`,
'golden-soup':`Chicken|The main character. The meat is steamed on its own, so it stays juicy and clean. The soup around it is thick and rich, and the two taste very different. Keep the bowls small.
Chicken feet and trotter|They don’t add much taste. They make the broth so thick that it sticks to your lips. That’s why it wants rice or thin noodles next to it.
Jinhua ham and dried scallop|The salt and the depth. The ham is a little funky, and the scallop is sweet and tastes of the sea. You only need a little of each.
Jujube and goji|Gently sweet and fruity. They soften the salt of the ham. They steep only at the end, because jujubes turn bitter when they’re boiled hard.
White pepper|Warm and a little sharp. It’s the one thing that cuts through the broth right now. It goes on last, so you smell it first.
Still missing|Something sour. The soup is very heavy, and pepper can’t do that job alone. Next time there’s a ginger-scallion dip on the side for the chicken.`,
'creme-brulee':`Custard|The main character. Cold, smooth and very rich, almost all cream and egg yolk. It’s baked slowly, so it only just holds together. It’s mild, so it needs the burnt sugar.
Vanilla|Warm and sweet-smelling. It makes the cream taste like more than cream. It steeps in the hot cream first, so it’s in every spoonful.
Burnt sugar|Dark, bitter and hard as glass. The bitterness is what keeps this from being too sweet. And the crack is the only crunch.
Salt|A little, in the custard. You don’t taste it. It makes the cream and egg taste fuller.`,
'akadashi-bordelaise':`Saikyo miso|Sweet, mild and creamy. It was meant to be the main character, but nothing led this soup. I was out of red miso, which is darker, saltier and a little bitter.
Merlot and shallot|The sharp part, and the French part. Cooked down together, they taste like a wine sauce for steak. They’re also the only acid, and a splash of vinegar on top didn’t fit.
Yanagi mushrooms|Earthy, and browned in butter. They bring the roasted taste that meat would bring in a French sauce. The dried shiitake in the dashi backs them up.
Pine nuts|Toasted, sweet and a little fatty. They’re the crunch in a soft, warm bowl. They didn’t give the soup a direction, though.
What was missing|One clear lead, and something green. It tasted confusing without them. That became the maitake akadashi.`,
'soy-pan-sauce':`Red wine|The main character, with the browned bits from the steak pan. It’s deep, fruity and a little bitter. Cooking it down first takes away the raw alcohol.
Soy sauce|The salt and the savory depth, where you’d normally use stock. It tastes like more of the crust. Don’t add any other salt.
Shallot and butter|Sweet and round. They soften the wine and the soy. The butter also gives the sauce its shine and helps it cling.
Cabernet vinegar|Just a small splash, off the heat. It keeps a dark, rich sauce from feeling heavy. It goes in last, so it still smells bright.`,
'goat-cheese-danbing':`Goat cheese|The main character. It’s cold, creamy and tangy, so it’s rich and sharp at the same time. It goes in cold, against a hot, crisp wrapper.
Egg and danbing|Warm, soft egg on one side and a crisp wrapper on the other. Both are mild. They give the cheese something plain to sit on.
Tomato|Juicy, sweet and sour. It loosens up the thick cheese. It’s salted and drained first, so it tastes stronger and doesn’t make the roll soggy.
Arugula|Peppery and a little bitter. It keeps the egg and cheese from feeling heavy. It’s also the fresh, green part.
Ketchup|Sweet and sour, on the side. You choose how much goes on, and the wrapper stays crisp.`,
'koji-calamari':`Squid|The main character. It’s sweet and mild, with a clean bite. A hard, fast char gives it some smoke and bitterness. It has almost no fat, so the oil underneath matters.
Shio koji|Salty, a little sweet and very savory. It seasons the squid before it’s cooked, and it helps it brown. Because of it, there’s no need for anchovy, dashi or miso.
Green onion and shiso oil|The fat and the herbs in one. The onion is sweet and sharp, and the shiso is cool, a bit like mint. It freshens up the char.
Ponzu and seared lemon|The acid. The ponzu is sour and salty, and it wakes up the oil. The seared lemon is softer and sweeter, for squeezing on as you eat.
Crisp tentacles|The crunch, next to tender slices. They’re fried on their own, so you get the same squid in two ways. They go on top, to stay crisp.`,
'beef-tendon-oden':`Beef tendon|The main character, for how it feels more than how it tastes. Hours of slow cooking turn it soft, sticky and almost like jelly. It gives the broth its body. It’s mild, so the dashi has to do the seasoning.
Dashi, soy and mirin|Savory, a little smoky and a little sweet. It’s kept light on salt, because the fish cakes bring their own. It soaks into everything in the pot.
Daikon|Clean, juicy and a little sweet. It holds a lot of broth, so it’s like a drink between richer bites. It’s cooked on its own, so it keeps its shape.
Green apple|Sour and still a bit firm. It goes in for the last few minutes. It cuts through a soft, sticky stew.
Rice vinegar|Just a little, when you serve it. You shouldn’t taste vinegar. It keeps the broth from feeling heavy.`,
'beef-wellington':`Tenderloin|The main character. It’s the softest cut, but also a mild one, with very little fat. So the layers around it have to bring salt, depth and crunch. It’s cooked first and baked from frozen, to stay pink.
Shiitake and maitake|Dark, earthy and very savory. They’re cooked until they’re dry, which makes them stronger and keeps the pastry crisp. They give the beef the depth it doesn’t have.
Prosciutto and Dijon|The ham is salty and a little sweet. The mustard is sharp and hot. Together they season the beef from the outside in.
Buckwheat and pastry|The pastry is buttery and crisp, against very soft meat. The thin buckwheat crêpe is toasted and nutty. It also keeps the juice away from the pastry.
Madeira sauce|Sweet and nutty from the wine, then sharp from the vinegar at the end. That acid cuts the pastry and the butter. A short steep of katsuobushi adds some smoke.`,
'brown-butter-banana-bread':`Banana|The main character. Very ripe ones are sweet and smell the strongest. But banana has almost no sharpness, and that’s why banana bread can taste flat. The rest is there to fix that.
Brown butter|Nutty and warm, a bit like hazelnut. It gives the banana something deeper to sit on. It also picks up the walnuts.
Applesauce|The quiet acid. You won’t taste apple. It makes the banana brighter and keeps the bread moist.
Walnuts|Toasted, crunchy and a little bitter. They break up a soft, sweet loaf. The bitterness is as useful as the crunch.
Cinnamon sugar|A thin, crisp top. You taste the spice first and the banana after. It’s only on top, so it doesn’t cover the middle.`,
'king-salmon-confit':`King salmon|The main character. It’s the fattiest salmon, and cooked this gently it should be silky all the way through. One side is seared, for some crust. Kombu, lime and salt go in first, because last time it tasted flat.
Miso and ginger butter sauce|Rich, savory and a little sweet. The ginger is a clean heat that cuts the butter. It’s there to add depth to the fish, not to hide it.
Kumquat and pickled shallot|The sharp parts. Kumquat is sour, sweet and a little bitter from its peel. With this much fat on the plate, you need both.
Gobo nest and salmon skin|The crisp parts. Gobo is earthy and a little sweet, and the skin is salty. They’re there because the salmon has no crunch of its own.
Smoked roe|Small, salty pops of smoke. It’s the same kind of flavor as the salmon, only louder. Go easy, because it’s the saltiest thing on the plate.`,
'octopus-terrine':`Octopus|The main character, sliced cold. It’s clean, a little sweet and firm, held together by its own jelly. Cold food tastes milder, so the sauces around it are strong.
Roasted pepper gel|Sweet and a little smoky from the broiler. Lemon keeps it from tasting like jam. It’s the main sauce, so the slice sits right on it.
Lemon mascarpone|Cool, thick and creamy. Octopus is lean, and this is the fat it needs. The zest keeps it fresh.
Paprika oil|Warm and a little sweet, on a cold plate. It links the octopus to the peppers. A thin streak is enough.
Puffed rice paper|Light and very crisp, with almost no taste. It’s only there for the crunch. Keep it off the gel, or it goes soft.`,
'squash-pasta':`Gold bar squash|The main character, three ways. Blended, it’s the sauce, sweet and mild. Broiled, it has some char, and fried, it’s crisp. That way a quiet vegetable can carry a whole plate.
Meyer lemon|Soft and floral, and not too sour. It goes in last, off the heat, so it stays bright. Without it, squash and cheese would taste flat.
Olive oil and Parmigiano|They bring the fat, salt and depth that squash doesn’t have. The peppery oil at the end adds a little bitterness. The cheese stays low, or it takes over.
Toasted pine nuts|Crunchy, sweet and nutty. Toasting makes them strong enough for a hot sauce. In the salad they stay raw.
Mint|Cool and fresh, on a warm, rich pasta. It goes on at the end.`,
'mushroom-risotto':`Mushrooms|The main character, twice. White mushrooms make a light stock that goes into every grain of rice. Brown ones are seared hard, for a roasted, meaty taste on top. One is the background, and the other is the bite.
Cured yolk|Salty, rich and very savory. It takes the place of Parmesan, and both together would be too much. It also brings out the butter in the rice.
White wine|The sharp part under the butter and starch. It’s cooked until it’s dry, so only the acid stays. Risotto feels heavy without it.
Asparagus|Green, sweet and still firm. Everything else is soft and brown. It’s the fresh bite in between.
Truffle oil|Almost all smell. It goes on last, because heat kills it. I left out garlic, parsley and lemon zest, so nothing gets in its way.`,
'rockfish-mosaic':`Rockfish|The main character. It’s lean, clean and mild, so it’s easy to cover. Cooked gently in a tight roll, it should stay moist. Everything else is there to give it fat, salt and crunch.
Nori|Savory and a little smoky, like the sea. It runs through every slice, so it seasons the fish from the inside. It also makes the pattern.
Butter sauce|The fat that the fish doesn’t have. Wine, vinegar and lemon are built in, so it’s rich and sharp together. If the plate feels heavy, add lemon.
Parsley oil|Green, fresh and a little peppery. It breaks up the butter. Keep it to drops, so the sauce still leads.
Fried gobo|Thin, crisp and earthy, with a little bitterness. It’s the only crunch on the plate. It fits the nori much better than the Parmesan crisp I first had in mind.`,
'coconut-curry-salmon':`Salmon|The main character. It’s cooked from one side only, so the bottom is firm and the top is silky. Nothing is browned, so it should taste clean and buttery. The sauce goes around it, so you taste the fish first.
Coconut milk|Sweet, round and rich. It carries the spice and makes it gentle. On its own, next to fatty salmon, it would be too much.
Curry and ginger|Warm, a little bitter and a little hot. They stop the coconut from tasting like dessert. Toasted in oil first, the curry powder loses its dusty taste.
Wine and lemon|Two acids, because there are two rich things. The wine cooks into the sauce. The lemon goes in at the end and stays bright.
Cauliflower, carrot and turnip|Sweet, mild and still firm. They’re the lighter bites between fish and sauce. There’s nothing crisp on this plate yet, so don’t overcook them.`,
'maitake-akadashi':`Maitake|The main character. It’s one big cluster, pressed in a hot pan until the edges are dark and crisp. It’s earthy and almost meaty. The first version had no clear lead, so here the soup stays behind the mushroom.
Red miso|Dark, salty and a little bitter. It has the weight that the sweet Saikyo miso didn’t. It’s strong enough to stand next to red wine.
Merlot and shallot|The wine is sharp and fruity, and it’s the only acid. The shallot turns sweet as it cooks. Together they soften the salt of the miso.
Basil oil|Sweet, green and fresh. It’s the note the first version was missing. A few drops float on top, so you smell it before you drink.`,
'toasted-rice-pudding':`Rice and milk|The main character. It’s cold, creamy and lightly salted, with a toasted taste from the rice. It has to be good on its own, before anything goes on top. So the rest is kept small.
Nutmeg|Warm and a little sweet. It makes the milk taste richer without more cream. Two or three strokes are enough.
Warm apple|Sour, soft and buttery, with all the cinnamon in the bowl. Warm apple on cold pudding wakes it up. It’s a spoonful on top, not half of the dish.
Yogurt and honey|The yogurt makes it a little fresher. The honey makes it sweet, but less than sugar would. Too much of either would hide the rice.
Walnuts|Toasted, salted and a little bitter. They’re the only crunch. The bitterness keeps a sweet, milky bowl in check.`,
'peppercorn-sauce':`Black and green pepper|The main character, in two forms. Black pepper is hot and sharp. Green pepper is milder and fresher, so the sauce isn’t only heat. Toasting them in the steak pan brings out the smell.
Demi-glace|The deep, savory part. It tastes like beef, so the sauce belongs to the steak. It also gives it body.
Cream|Cool and round. It softens the pepper and makes it last longer. Too much would bury the demi-glace.
Cognac|Warm, a little sweet and fruity. Most of it cooks away and leaves the taste behind. A splash at the end brings back the smell.
Lemon|Only a squeeze. Cream, beef and butter need something sharp. It goes in last, so it stays fresh.`,
'red-wine-sauce':`Red wine|The main character. It’s cooked down to a syrup, so it’s dark, fruity and strong. That also makes it sharper, so the rest has to soften it.
Ruby port|Sweet, with more dark fruit. It balances the vinegar and the wine. If the sauce is too sharp, a little more port fixes it.
Vinegar|It goes in early and cooks down. It’s there to cut a rich steak. This way it’s part of the sauce and doesn’t stand out.
Demi-glace and butter|The demi-glace is savory and gives it body. The butter makes it smooth and shiny. Together they turn a sharp syrup into a sauce.
Tarragon|Green, with a little anise. It lifts a sauce that’s otherwise all dark and deep. It’s strained out, so only the taste stays.`,
};
const SUPPORT={
'beurre-blanc':`Chanterelles|Earthy, and browned in butter. They didn’t really fit this plate, so the next cook leaves them out.
Basil oil|Green and fresh, and it looks good against the pale sauce. Chive would suit the butter better.`,
'pizzetta':`Arugula|Peppery and green, and it gives the plate some color. Only one of mine had it, so it isn’t in the recipe yet.`,
'sicilian-coffee':`Ice|It cools the coffee at once, and some of it melts into the glass. That’s why the coffee is brewed so strong.`,
'rice-pudding':`Dried apple|Chewy and sweet, and it tells you right away that this is an apple dessert. The recipe below uses warm apple instead.
Walnuts|Toasted and a little bitter, for some crunch. In the recipe below, the milk crumb does that.`,
'piped-butter-cookies':`Matcha|Grassy and a little bitter, against the sweet butter. It’s also what makes this a tree. The recipe below is the plain dough.
Cocoa|Dark and a little bitter. It’s there to be the trunk.`,
'salmon-ochazuke':`Nori|Crisp for a moment, then soft and savory in the tea. The dark strips also look good against the salmon.`,
'bonito-crudo':`Grapefruit|Sour and a little bitter, next to a rich fish. It also brings a lot of the color.`,
'miso-black-cod':`Scallion|Green, crisp and a little sharp, on top of a sweet glaze. The curls make a simple piece of fish look finished.`,
'beef-tendon-oden':`Fried tofu|Soft and a little oily. It soaks up the broth, like the daikon does.`,
'king-salmon-confit':`Shiso oil|Green and cool, a bit like mint. The drops freshen up the butter sauce, and they look good in it.`,
'squash-pasta':`Linguine|Plain and chewy, so the squash can lead. It gives the sauce something to cling to.`,
'maitake-akadashi':`Green onion|Green and a little sharp. It’s a small thing, mostly for freshness and color.`,
'peppercorn-sauce':`Chives|Mild and green, on top of a heavy sauce. They’re optional, and partly there for the look.`,
'red-wine-sauce':`Shallot|Sweet once it’s cooked soft. It’s the base under the wine, and it gets strained out at the end.`,
};
const AT={
'ny-strip':{'pearl onion':'Chanterelles and pearl onions'},
'beurre-blanc':{'pomegranate':'Shallot and pomegranate'},
'sicilian-coffee':{'coffee and honey':'Coffee'},
'matcha-latte':{'matcha and honey':'Matcha','cold milk':'Milk'},
'rice-pudding':{'rice pudding':'Custard and rice'},
'piped-butter-cookies':{'matcha cookie':'Matcha'},
'salmon-ochazuke':{'tea and dashi':'Green tea'},
'wagyu-two-ways':{'thyme':'Pepper and thyme','shallot':'Shallot in Cabernet vinegar'},
'reverse-sear-ribeye':{'red wine and shallot':'Red wine'},
'mulled-zinfandel':{'apple':'Fresh apple'},
'apple-oatmeal-cookies':{'dried apple':'Apple'},
'squash-salad':{'zucchini':'Gold bar squash'},
'fried-chicken':{'chicken thigh':'Chicken'},
'miso-black-cod':{'torched miso':'Torched edges'},
'seafood-pasta':{'shrimp':'Mussels, shrimp and squid','squid':'Mussels, shrimp and squid'},
'golden-soup':{'whole chicken':'Chicken','golden broth':'Chicken feet and trotter'},
'creme-brulee':{'vanilla custard':'Custard'},
'akadashi-bordelaise':{'miso and Merlot':'Saikyo miso'},
'soy-pan-sauce':{'red wine and soy':'Red wine'},
'koji-calamari':{'seared lemon':'Ponzu and seared lemon'},
'beef-wellington':{'beef tenderloin':'Tenderloin','mushrooms':'Shiitake and maitake','puff pastry':'Buckwheat and pastry'},
'brown-butter-banana-bread':{'banana bread':'Banana'},
'octopus-terrine':{'rice paper':'Puffed rice paper','red pepper gel':'Roasted pepper gel'},
'squash-pasta':{'pine nuts':'Toasted pine nuts'},
'mushroom-risotto':{'cremini':'Mushrooms','cured egg yolk':'Cured yolk'},
'coconut-curry-salmon':{'coconut curry':'Coconut milk'},
'maitake-akadashi':{'red miso and Merlot':'Red miso'},
'toasted-rice-pudding':{'rice pudding':'Rice and milk'},
'peppercorn-sauce':{'black pepper':'Black and green pepper','green peppercorn':'Black and green pepper'},
'red-wine-sauce':{'red wine and port':'Red wine'},
};
const read=O=>Object.fromEntries(Object.entries(O).map(([k,v])=>[k,v.split('\n').map(l=>l.split('|'))]));
export const balance=read(B),support=read(SUPPORT);
// The note a sketch name opens: the one listed in AT, or the one whose name has that word in it
export const noteFor=(id,name,N)=>{const w=AT[id]?.[name],k=x=>x.toLowerCase();let i=N.findIndex(x=>x[0]===w);if(w)return i;i=N.findIndex(x=>k(x[0])===k(name));return i>-1?i:N.findIndex(x=>k(x[0]).includes(k(name)))};
