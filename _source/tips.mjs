// The Kitchen tips page. [group, [tip, one or two short sentences], ...]. Plain words, no numbers that need converting.
// A third part is for the search box only: other words people might type. It never shows.
// Every tip has been checked against the kitchen rules and for food safety. Leo reads new ones before they go live.
// Where the list started. It shows at the bottom of the page.
export const credit='Some of these started with <a href="https://youtu.be/sK-4930SVrQ">this video</a>. The rest come from my own cooking.';
export const tips=[
['Before you cook',
 ['Freeze the ginger, then grate it','It turns to fine snow, with no strings. Put the rest back in the freezer.','grater'],
 ['Stop the bowl from sliding','Set it on a damp towel. It works under a cutting board too.','slip mixing chopping'],
 ['Zest first, then juice','Take only the colored part. The white part under it is bitter.','lemon lime orange citrus'],
 ['Peel a lot of garlic','Soak the cloves in hot tap water for half an hour. The skins slip off.','clove'],
 ['Wet your hands for sticky things','Minced meat, dough and rice won’t cling to them.','meatballs rice balls ground'],
 ['Halve cherry tomatoes all at once','Hold them between two flat lids and slide a serrated knife through the gap.','cut slice'],
 ['Firm up meat before you dice it','A short time in the freezer and it cuts into clean cubes. I do this for <a href="tartare.html">steak tartare</a>.','beef steak slice cut freeze'],
 ['Soak raw onion and shallot in ice water','Ten minutes takes the harsh edge off and keeps the crunch.','sharp salad'],
 ['Cut limes around the middle','Not from end to end. You’ll get more juice.','lemon citrus'],
 ['Crack eggs on the counter','Not on the edge of the bowl. Less shell falls in.']],
['At the stove',
 ['Dry it, then brown it','A wet surface steams. An hour uncovered in the fridge does more than any trick in the pan.','steak meat beef fish chicken sear crust'],
 ['Salt meat right before the pan, or the day before','In between, the salt pulls out water and the surface stays wet.','steak beef brine season'],
 ['Weigh the empty pan','Then you can stop a sauce or a pudding by weight, not by guessing. The <a href="rice-pudding.html">rice pudding</a> depends on it.','scale reduce'],
 ['Start garlic in cold oil, and pull it early','It keeps cooking after it leaves the oil. Lift it out just before it turns golden. More in <a href="garlic-chips.html">garlic chips</a>.','fry chips crisp burnt bitter'],
 ['Cook the water out of mushrooms first','Dry pan, no fat, until they squeak. Then add the butter and they brown.','fry sear'],
 ['Soften onions faster','Start them with salt, a splash of water and a lid. Take the lid off to brown them.','shallot caramelize'],
 ['Wine early, lemon late','Wine and vinegar can take the heat. Lemon loses its smell, so it goes in off the heat.','acid sour citrus sauce'],
 ['Butter goes in off the heat','A butter sauce splits if it gets too hot.','broken'],
 ['Strain an egg before you poach it','The watery white drains away, and what’s left holds together.','poached'],
 ['Fried food rests on a rack','Paper traps steam underneath and softens the crust.','fry crisp soggy deep']],
['When it goes wrong',
 ['It tastes flat','Check the salt first, then add a few drops of acid. In that order, or you’ll add too much acid.','bland boring season lemon vinegar'],
 ['It’s too salty','Add more of everything that isn’t salty. A potato in the pot only soaks up salty liquid. It doesn’t take the salt out.','oversalted sauce soup stew'],
 ['The mayo split','Start again with a fresh egg yolk, and whisk the split mayo into it slowly.','mayonnaise sauce broken'],
 ['The butter sauce split','Take it off the heat and whisk in a splash of cold water or cream.','broken beurre blanc'],
 ['The stock is greasy','Chill it overnight and lift the fat off. In a hurry, fill a metal ladle with ice and glide its base over the top. The fat sticks to it.','soup broth fatty oil']],
['Keeping things',
 ['Freeze herb and garlic oils','In an ice cube tray, so you can take one at a time. They’re only safe for 4 days in the fridge, and never at room temperature. See <a href="basil-oil.html">basil oil</a>.','store keep'],
 ['Wrap herbs in a damp paper towel','Then a bag, in the fridge. Not basil, which turns black in the cold. Keep that in a glass of water on the counter.','parsley cilantro mint store keep'],
 ['Freeze thyme on the stem','The frozen leaves fall off when you rub it.','herb herbs store'],
 ['Wash berries in vinegar and water','One part vinegar to four parts water, then rinse. Dry them fully before they go in the fridge.','raspberry strawberry blueberry fruit mold store'],
 ['Freeze old bread before you slice it','Half frozen, it cuts paper thin. Bake the slices between two trays for flat, crisp toasts.','toast crouton stale'],
 ['Fill a squeeze bottle without a funnel','Squeeze the air out, dip the tip in the sauce and let go.','sauce']],
];
// The shortcuts under the search box. The build stops if one of them finds nothing.
export const tipTries=['garlic','onion','steak','egg','herbs','sauce','freeze','too salty'];
