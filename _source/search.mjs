// What the search box on the All recipes page knows, besides the title, the collection and the ingredient names.
// tags: the style, the main thing and the way it's cooked. Every dish needs a line, or the build stops.
// Never tag a diet or an allergen ("vegetarian", "nut free"). People could rely on it, and the search can't promise that.
export const tags={
'ny-strip':'French steak beef oven seared','beurre-blanc':'French Japanese steak beef oven seared','tartare':'French beef raw','donburi':'Japanese beef steak grilled rice bowl',
'reverse-sear-ribeye':'French Japanese steak beef oven seared rice bowl donburi','beef-wellington':'British beef baked sous vide','wagyu-two-ways':'steak beef sous vide seared','beef-tendon-oden':'Japanese beef stew 關東煮',
'pizzetta':'Taiwanese Italian pizza 蛋餅','squash-salad':'Italian salad broiled torched','octopus':'Mediterranean seafood seared','goat-cheese-danbing':'Taiwanese breakfast 蛋餅','octopus-terrine':'Mediterranean seafood cold',
'bonito-crudo':'Japanese Italian fish raw torched tataki','miso-black-cod':'Japanese fish broiled torched','rockfish-mosaic':'French Japanese fish sous vide','coconut-curry-salmon':'French fish curry','king-salmon-confit':'Japanese French fish sous vide','salmon-ochazuke':'Japanese fish raw torched rice bowl 茶泡飯','koji-calamari':'Japanese seafood seared',
'golden-soup':'Chinese Taiwanese chicken pressure cooker 雞湯','akadashi-bordelaise':'Japanese French miso soup 味噌湯','maitake-akadashi':'Japanese French miso soup 味噌湯','sake-clam-soup':'Japanese seafood shellfish',
'fried-chicken':'Taiwanese Italian fried 鹽酥雞','seafood-pasta':'Italian shellfish','squash-pasta':'Italian fried broiled','mushroom-risotto':'Italian',
'matcha-latte':'Japanese iced tea 抹茶','sicilian-coffee':'iced 西西里咖啡','mulled-zinfandel':'hot or iced wine',
'creme-brulee':'French dessert baked torched','rice-pudding':'American dessert cold','toasted-rice-pudding':'American dessert cold','brown-butter-banana-bread':'American dessert baked','piped-butter-cookies':'Danish dessert baked 曲奇','apple-oatmeal-cookies':'American dessert baked',
'basil-oil':'make ahead herb','garlic-chips':'make ahead fried crisp','raspberry-gel':'French make ahead','pickled-shallot':'pickle make ahead','pickled-lemon':'pickle make ahead','pickled-kumquat':'pickle make ahead','tomato-oil':'Italian make ahead','ginger-scallion-dip':'Chinese Cantonese sauce',
'dashi':'Japanese kombu stock broth make ahead 出汁 高湯','soy-pan-sauce':'French Japanese steak sauce','veal-stock':'French make ahead','roast-chicken-stock':'French brown stock broth soup pressure cooker make ahead 高湯','blended-consomme':'French clear soup','ice-filtered-consomme':'French clear soup','peppercorn-sauce':'French steak sauce','red-wine-sauce':'French steak sauce'};
// Other names people type. If an ingredient holds the word on the left, the words on the right find it too.
export const also=[
[/scallion|green onion/,'scallion green onion spring onion 蔥'],[/shrimp/,'prawn 蝦'],[/squid|calamari/,'squid calamari 花枝'],[/gobo/,'burdock'],[/zucchini/,'courgette'],[/squash/,'squash 櫛瓜'],[/arugula/,'rocket'],[/daikon/,'radish 白蘿蔔'],
[/maitake|shiitake|chanterelle|yanagi|cremini/,'mushroom 菇'],[/walnut|pine nut/,'nut nuts'],[/granny smith|pink lady|applesauce/,'apple'],[/peppercorn/,'pepper'],[/lemon|lime|grapefruit|orange|kumquat|ponzu/,'citrus'],
[/parmigiano/,'parmesan cheese'],[/mascarpone|goat cheese/,'cheese'],[/yogurt/,'yoghurt'],[/chili/,'chilli chile'],[/^salmon|king salmon|rockfish|bonito|cod fillet|smoked salmon/,'fish 魚'],[/shrimp|mussel|squid|clam|octopus/,'seafood 海鮮'],
[/ny strip|ribeye|tenderloin|wagyu|beef fillet/,'beef 牛肉'],[/chicken/,'雞肉'],[/trotter|prosciutto|jinhua/,'pork'],[/tarragon|basil|mint|parsley|shiso|thyme|chives/,'herb herbs'],[/linguine|long pasta/,'pasta noodles'],[/merlot|bordeaux|zinfandel/,'red wine'],
[/katsuobushi/,'bonito flakes'],[/miso/,'味噌'],[/天目湖/,'tea green tea'],[/蛋餅/,'danbing wrapper'],[/egg/,'蛋'],[/capers/,'caper']];
// Names that keep their capital in "Has Merlot".
export const proper=/^(NY|Granny|Pink|Parm|Greek|Meyer|Made|Madras|Merlot|Dijon|Saikyo|Pinot|Jinhua|Shaoxing|Zinf|Treb|Worc|Cabernet|Carna|MSG)/;
// Left out of the index, because nearly every recipe has them.
export const skip=/^(hot |cold )?water$|^(fine |flaky )?salt$|^ice$|black pepper$|^cracked pepper$|^oil$|^bag juice$|^pasta water$|^poaching liquid$|^fat trim$|^fat-cap trim$|^beef trim$/i;
// The shortcuts under the box. The build stops if one of them finds nothing.
export const tries=['Japanese','Taiwanese','Italian','French','steak','miso','raw','sous vide','30 min or less'];
