"""Fourth batch of Roblox item pages: items that are trending on the Marketplace right now (data only; rendered by itempageslib.py).

Trending was read from Roblox's own Marketplace sorts (best selling and most favorited, by day and by week, plus a
Christmas and Santa keyword search) on December 12, 2026. Prices, IDs, status and RAP came from Roblox's catalog and
resale-data endpoints the same day and were matched against wiki, ID and trading sites. A fact that only one source
gave us was left out. Copy is our own wording."""
CK = "December 12, 2026"
CK_ISO = "2026-12-12"
MOD_TZ = "2026-12-12T09:20:00-05:00"
PUB_TZ = "2026-12-12T09:20:00-05:00"


def _a(n, slug):
    return f"https://www.roblox.com/catalog/{n}/{slug}"


def _b(n, slug):
    return f"https://www.roblox.com/bundles/{n}/{slug}"


POPULAR2 = [
 # ------------------------------------------------------------------ FREE
 dict(
  key="silly-fun", name="Silly Fun", kind="free", rid=299652, itype="Bundle", type_label="Dynamic head (face)",
  roblox_url=_b(299652, "Silly-Fun"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Silly Fun Face Roblox: How to Get the Free Dynamic Head",
  desc="Silly Fun is a free Roblox dynamic head with a goofy grin and tongue, around since 2009. See its bundle ID and how to get it for 0 Robux. Get it today!",
  h1="Silly Fun Face: How to Get the Free Dynamic Head on Roblox",
  lede="Silly Fun is a goofy, tongue-out face that Roblox has sold since 2009 and still gives away for 0 Robux. It is one of the best-known faces on the platform.",
  extra_rows=[("Bundle ID", "299652"), ("Classic face ID", "7699174"), ("First sold", "February 2009")],
  about=[
   "Silly Fun is one of the longest-running faces on the platform. Roblox first listed it in February 2009 as a classic face, and the description still reads \u201cSuper Silly Fun Face?\u201d Today it is sold as a bundle called a dynamic head, which means the face can move and change expression instead of staying frozen.",
   "The older face asset, ID 7699174, is still how many sites and guides refer to it, while the bundle you actually get now carries ID 299652. A lopsided grin with the tongue sticking out and tiny dot eyes makes it a favorite for joke avatars, and because it costs nothing, a new account can wear it on day one.",
  ],
  steps=[
   ("Open the Silly Fun page.", "Press the Marketplace button in the box on this page, or search for Silly Fun and set the creator to Roblox."),
   ("Check the price.", "It should say Free and the creator should be Roblox. If you see a Robux price, you opened a different item."),
   ("Press Get.", "Confirm the pop-up and the bundle is added to your inventory."),
   ("Wear it.", "Open the Avatar Editor, go to Head & Body, then Heads, and select Silly Fun. Dynamic heads show the animation only if your avatar can use them."),
  ],
  tips=[
   "Dynamic heads can move their mouth and brows, so test the face in a game that supports facial animation before you decide it fits.",
   "A plain outfit keeps attention on the face. A colorful costume plus this grin goes for a more chaotic look.",
  ],
  faq=[
   ("Is the Silly Fun face free?", f"Yes. On {CK} Roblox listed it at 0 Robux and it was on sale. Prices can change, so check the page before you press Get."),
   ("What is the Silly Fun item ID?", "The bundle ID is 299652. The older classic face it replaced used ID 7699174. Neither number is a code you redeem."),
   ("When did Silly Fun come out?", "February 2009, according to the Roblox Wiki and Roblox Den. It has stayed in the Marketplace ever since."),
  ],
  sources=[
   ("Silly Fun (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/bundles/299652/Silly-Fun", "name, bundle ID, creator, price 0, on sale, description"),
   ("Catalog:Silly Fun (Roblox Wiki)", "https://robloxs.wiki/wiki/catalog/silly-fun/", "February 6, 2009 release, free, classic face ID 7699174, dynamic head"),
   ("Silly Fun: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/faces/silly-fun", "released February 2009, asset ID 7699174, how to claim"),
  ],
 ),
 dict(
  key="man-face", name="Man Face", kind="free", rid=949, itype="Bundle", type_label="Dynamic head (face)",
  roblox_url=_b(949, "Man-Face"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Man Face Roblox: How to Get the Free Dynamic Head",
  desc="Man Face is a free Roblox dynamic head from 2012 with a heavy-browed smirk, liked by over 180,000 players. See its ID and how to get it. Get it now!",
  h1="Man Face: How to Get the Free Dynamic Head on Roblox",
  lede="Man Face is a heavy-browed smirk that Roblox has offered since 2012. It costs 0 Robux and has been favorited by well over 180,000 players.",
  extra_rows=[("Bundle ID", "949"), ("Classic face ID", "86487700"), ("First sold", "2012")],
  about=[
   "Man Face dates back to 2012 as a classic face. It is now sold as a dynamic head, so the face you get is a bundle that contains the head itself, a mood setting and a set of brows. The listing greets visitors with \u201cHey there, handsome!\u201d",
   "More than 180,000 players have favorited it. Part of the draw is the expression: thick brows and a one-sided smirk that fit a serious character just as easily as a joke one. Because it is free, it also works as a spare face to try before you spend Robux on a fancier one.",
  ],
  steps=[
   ("Open the listing.", "Use the Marketplace button on this page, or search for Man Face and filter the creator to Roblox."),
   ("Confirm it is free.", "Look for Free and Roblox as the creator before you press anything."),
   ("Press Get.", "Approve the pop-up and the bundle lands in your inventory."),
   ("Equip it.", "In the Avatar Editor, open Head & Body, choose Heads, and pick Man Face. Remove any other face first so they do not stack."),
  ],
  tips=[
   "Its brows are part of the bundle, so you do not need a separate eyebrow item to match.",
   "Put it on with a free outfit from our items list for a complete zero-Robux look.",
  ],
  faq=[
   ("Is Man Face free on Roblox?", f"Yes. On {CK} it was listed at 0 Robux and on sale from Roblox."),
   ("What is the Man Face item ID?", "The bundle ID is 949. The classic face it came from uses ID 86487700. These are catalog numbers, not codes."),
   ("What does the Man Face bundle include?", "A head, a mood setting and brows, according to the Roblox listing. It is a dynamic head, so it can animate."),
  ],
  sources=[
   ("Man Face (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/bundles/949/Man-Face", "name, bundle ID, creator, price 0, on sale, bundle contents, favorites"),
   ("Catalog:Man Face (Roblox Wiki)", "https://robloxs.wiki/wiki/catalog/man-face/", "2012 release, free, classic face ID 86487700, favorites over 186,700"),
   ("Man Face: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/faces/man-face", "2012 release, asset ID 86487700, how to claim"),
   ("Man Face Roblox ID code (RobloxID)", "https://robloxid.com/animation/man-face-949/", "item code 949, price free, creator Roblox"),
  ],
 ),
 dict(
  key="zip-hoodie-black", name="Zip Hoodie - Black", kind="free", rid=7192553841, itype="Asset", type_label="Layered jacket",
  roblox_url=_a(7192553841, "Zip-Hoodie-Black"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Zip Hoodie - Black Roblox: How to Get It for Free",
  desc="The Zip Hoodie - Black is a free layered jacket from Roblox with nearly 500,000 favorites. See its item ID and how to get and wear it. Get the hoodie today!",
  h1="Zip Hoodie - Black: How to Get the Free Layered Jacket on Roblox",
  lede="The Zip Hoodie - Black is a free layered jacket made by Roblox. Nearly 500,000 players have favorited it, and it costs nothing.",
  extra_rows=[("Item ID", "7192553841"), ("Type", "Layered jacket")],
  about=[
   "This is a plain black hoodie with a zipper down the front, built as layered clothing. Layered clothing wraps around an avatar\u2019s body and sits over other layers, so a hoodie like this can go on top of a shirt without poking through it. Roblox describes it as a laidback hoodie for a couch day or an adventure.",
   "Free layered pieces from Roblox are popular because they fit many body shapes and cost nothing. This one has close to 500,000 favorites, and black is easy to pair with almost any pants, hair or accessories, which is probably why so many people grab it first.",
  ],
  steps=[
   ("Open the official page.", "Press the Marketplace button on this page, or search for Zip Hoodie - Black and set the creator to Roblox."),
   ("Check price and creator.", "The price should read Free and the creator should be Roblox. Other creators sell similar hoodies for Robux."),
   ("Press Get.", "Approve the pop-up and the jacket is added to your inventory."),
   ("Wear it.", "In the Avatar Editor, open Clothing, then Jackets, and select Zip Hoodie - Black. Put a shirt under it if you want a layered look."),
  ],
  tips=[
   "Layered clothing looks best with a body that has the right scale, so check the fit in the editor before you save an outfit.",
   "Pair it with a free hairstyle and pants for an outfit that costs 0 Robux in total.",
  ],
  faq=[
   ("Is the Zip Hoodie - Black free?", f"Yes. On {CK} it was listed at 0 Robux, sold by Roblox and on sale."),
   ("What is the item ID for the Zip Hoodie - Black?", "The ID is 7192553841. It is the number in the item\u2019s Marketplace link, not a promo code."),
   ("Is it layered clothing?", "Yes. It is a layered jacket, so it fits over other clothing instead of replacing a shirt."),
  ],
  sources=[
   ("Zip Hoodie - Black (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/catalog/7192553841/Zip-Hoodie-Black", "name, ID, creator, price 0, on sale, description, favorites"),
   ("Catalog:Zip Hoodie - Black (Roblox Wiki)", "https://robloxs.wiki/wiki/catalog/zip-hoodie-black/", "free, jacket, layered clothing, description"),
   ("Zip Hoodie - Black: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/clothing/zip-hoodie-black", "asset ID 7192553841, description, how to claim"),
   ("Zip Hoodie - Black Roblox ID code (RobloxID)", "https://robloxid.com/animation/zip-hoodie-black-7192553841/", "price free, creator Roblox, favorites about 495,000"),
  ],
 ),
 dict(
  key="knit-sweater-black", name="Knit Sweater - Black", kind="free", rid=9240757332, itype="Asset", type_label="Layered sweater",
  roblox_url=_a(9240757332, "Knit-Sweater-Black"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Knit Sweater - Black Roblox: How to Get It for Free",
  desc="The Knit Sweater - Black is a free layered sweater from Roblox with over 300,000 favorites. See its item ID and how to get and wear it. Grab it today!",
  h1="Knit Sweater - Black: How to Get the Free Sweater on Roblox",
  lede="The Knit Sweater - Black is a free layered sweater made by Roblox, with more than 300,000 favorites. It costs nothing and suits winter outfits.",
  extra_rows=[("Item ID", "9240757332"), ("Type", "Layered sweater")],
  about=[
   "This is a chunky black knit sweater in Roblox\u2019s layered clothing format, the kind that wraps around the avatar\u2019s body rather than being painted on. Roblox gave it a short joke for a description: \u201cThe pickiest knit-pickers pick this knit.\u201d",
   "It has been favorited over 300,000 times, and in December a warm sweater is an obvious pick for winter outfits. It costs nothing, comes from Roblox itself, and a dark knit goes with scarves, beanies and most hair colors, so it is a low-effort base for a cozy look.",
  ],
  steps=[
   ("Open the item page.", "Use the Marketplace button on this page, or search for Knit Sweater - Black and filter the creator to Roblox."),
   ("Confirm it is free.", "The price should say Free. A Robux price means you are on a copy made by another creator."),
   ("Press Get.", "Approve the pop-up to add it to your inventory."),
   ("Put it on.", "In the Avatar Editor, open Clothing, then Sweaters, and pick Knit Sweater - Black."),
  ],
  tips=[
   "Add a free beanie or scarf from the free-items guide to finish a winter outfit without spending Robux.",
   "Save the look as an outfit so you can switch back after trying other layers.",
  ],
  faq=[
   ("Is the Knit Sweater - Black free?", f"Yes. On {CK} Roblox listed it at 0 Robux and it was on sale."),
   ("What is the Knit Sweater - Black item ID?", "The ID is 9240757332. It identifies the Marketplace item and is not a code you type in."),
   ("What kind of item is it?", "A layered sweater, so it sits over other clothes and adjusts to your avatar\u2019s body."),
  ],
  sources=[
   ("Knit Sweater - Black (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/catalog/9240757332/Knit-Sweater-Black", "name, ID, creator, price 0, on sale, description, favorites"),
   ("Catalog:Knit Sweater - Black (Roblox Wiki)", "https://robloxs.wiki/wiki/catalog/knit-sweater-black/", "free, sweater, layered clothing, description"),
   ("Knit Sweater - Black: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/clothing/knit-sweater-black", "asset ID 9240757332, description, how to claim"),
   ("Knit Sweater - Black Roblox ID code (RobloxID)", "https://robloxid.com/animation/knit-sweater-black-9240757332/", "price free, creator Roblox, favorites about 306,000"),
  ],
 ),
 dict(
  key="shrug", name="Shrug", kind="free", rid=3576968026, itype="Asset", type_label="Emote",
  roblox_url=_a(3576968026, "Shrug"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Shrug Emote Roblox: How to Get the Free /e shrug",
  desc="The Shrug emote is a free Roblox emote you play with /e shrug or the emote menu, with over 9 million favorites. See its item ID and how to equip it. Get it now!",
  h1="Shrug Emote: How to Get the Free /e shrug on Roblox",
  lede="Shrug is a free emote from Roblox that makes your avatar shrug its shoulders. More than 9 million players have favorited it, which puts it near the top of the emote charts.",
  extra_rows=[("Item ID", "3576968026"), ("Released", "August 2019"), ("Chat command", "/e shrug")],
  about=[
   "Shrug came out in August 2019 as part of Roblox\u2019s first group of emotes, listed in the announcement alongside Salute, Stadium, Tilt, Hello and Point. Its description fits the move perfectly: \u201cI was about to ask you the same question\u2026\u201d",
   "An emote is a short animation that you trigger on purpose, so it does not change how you walk the way an animation pack does. Shrug works for \u201cI don\u2019t know\u201d moments, awkward jokes and roleplay. With more than 9 million favorites on Roblox, it is one of the best-liked emotes there is, and it costs nothing.",
  ],
  steps=[
   ("Open the Shrug page.", "Use the Marketplace button on this page, or search for Shrug and set the creator to Roblox."),
   ("Check that it is free.", "The page should show Free with Roblox as the creator. Press Get and confirm."),
   ("Equip it.", "In the Avatar Editor, open the Emotes section and add Shrug to one of your emote slots."),
   ("Play it in a game.", "On PC, press the slash key and type /e shrug. On mobile or console, open the emote menu and choose Shrug. You must own it first."),
  ],
  tips=[
   "Games can switch emotes off, so if nothing happens, try a different experience before you assume something is wrong.",
   "Pair Shrug with Salute or Stadium for a small set of free emotes that cover most moods.",
  ],
  faq=[
   ("Is the Shrug emote free?", f"Yes. On {CK} it was on sale for 0 Robux, sold by Roblox."),
   ("How do I do the Shrug emote?", "Type /e shrug in chat on PC, or open the emote menu on mobile or console and select Shrug, after you have claimed it."),
   ("What is the Shrug item ID?", "The ID is 3576968026. It names the Marketplace item and is not something you redeem."),
  ],
  sources=[
   ("Shrug (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/catalog/3576968026/Shrug", "name, ID, creator, price 0, on sale, description, favorites over 9 million"),
   ("Expanding Emotes: More Animations, More Fun (Roblox Newsroom)", "https://about.roblox.com/newsroom/2019/08/expanding-emotes-more-animations-more-fun", "August 2019 first wave of emotes, Shrug in the list, /e command, emote menu"),
   ("Catalog:Shrug (Roblox Wiki)", "https://robloxs.wiki/wiki/catalog/shrug/", "free, August 2019, description, favorites"),
   ("Shrug: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/emotes/shrug", "August 2019, asset ID, how to claim"),
   ("Shrug Emote (Bloxed.gg)", "https://bloxed.gg/emotes/shrug", "/e shrug on PC, emote menu on mobile and console, claim first"),
   ("Shrug Roblox ID code (RobloxID)", "https://robloxid.com/animation/shrug-3576968026/", "price free, creator Roblox, favorites about 9.1 million"),
  ],
 ),
 # ------------------------------------------------------------------ PAID
 dict(
  key="adidas-community-animation-pack", name="adidas Community Animation Pack", kind="paid", rid=2623795, itype="Bundle", type_label="Animation pack",
  roblox_url=_b(2623795, "adidas-Community-Animation-Pack"), creator="adidas", price_label="300 Robux", badge="R$ 300", status="On sale",
  title="adidas Community Animation Pack Roblox: Price Guide",
  desc="The adidas Community Animation Pack costs 300 Robux and has about 3 million favorites. See its seven player-made moves, R15 needs and how to buy it. Read more!",
  h1="adidas Community Animation Pack: Price and How to Get It on Roblox",
  lede="This animation pack was voted into existence by players. It costs 300 Robux and has about 3 million favorites.",
  extra_rows=[("Bundle ID", "2623795"), ("Released", "June 6, 2025"), ("Includes", "Walk, run, idle, jump, swim, fall, climb")],
  about=[
   "adidas teamed up with the Catalog Avatar Creator game to build what both adidas and Roblox\u2019s own description call the first community-inspired animation pack. Players submitted ideas, and then the community voted for a winner in each category. adidas says more than 2 million Roblox users voted.",
   "The result is a seven-part pack that swaps your walk, run, idle, jump, swim, fall and climb for skating, grooving and wall-walking moves. Roblox lists the winners by username in the description, including AltiWyre, who won both walk and run. Roblox first listed it on June 6, 2025, and the page now shows adidas as the creator.",
  ],
  steps=[
   ("Check your body type.", "Animation packs work with R15 avatars. In the Avatar Editor, look at your body type and switch to R15 if needed."),
   ("Open the bundle.", "Press the Marketplace button on this page. Make sure the name says adidas Community Animation Pack and that you have the bundle, not one of its separate animations."),
   ("Buy it for 300 Robux.", "Press Buy and read the amount on the confirmation screen before you approve."),
   ("Equip the animations.", "In the Avatar Editor, open Animations and choose the adidas option for each slot you want to change."),
  ],
  tips=[
   "You can mix packs. Keep the adidas run and swim, and use a different pack for idle, if that suits you better.",
   "Some games use their own movement code and ignore your equipped animations, so test the pack in a game that uses normal avatar animations.",
  ],
  faq=[
   ("How much is the adidas Community Animation Pack?", f"300 Robux on {CK}. Roblox listed it as on sale."),
   ("Who made the animations?", "Community members. Winners in each category are credited by username in the item description, such as AltiWyre for walk and run."),
   ("When did the adidas Community Animation Pack come out?", "June 6, 2025, according to the Roblox page and the Roblox Wiki."),
  ],
  sources=[
   ("adidas Community Animation Pack (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/bundles/2623795/adidas-Community-Animation-Pack", "ID, creator adidas, price 300, on sale, winners, created June 6, 2025, favorites about 3 million"),
   ("Catalog:Adidas Community Animation Pack (Roblox Wiki)", "https://robloxs.wiki/wiki/catalog/adidas-community-animation-pack/", "300 Robux, June 6, 2025, community-voted, favorites 2.97 million"),
   ("Created with the community, for the community (adidas on LinkedIn)", "https://www.linkedin.com/feed/update/urn:li:activity:7338237190570733569", "first community-inspired animation pack, voting in Catalog Avatar Creator, over 2 million voters"),
  ],
 ),
 dict(
  key="christmas-hat-red-santa", name="Christmas Hat Red Santa", kind="paid", rid=72173440970233, itype="Asset", type_label="Hat accessory (UGC)",
  roblox_url=_a(72173440970233, "Christmas-Hat-Red-Santa-Holiday-New-Year-Natal"), creator="Chibi Couture", price_label="95 Robux", badge="R$ 95", status="On sale",
  title="Christmas Hat Red Santa Roblox: Price and How to Get It",
  desc="Christmas Hat Red Santa is a 95 Robux Santa hat by the Chibi Couture group with over 27,000 favorites. See its price, creator and how to buy it. Read the guide!",
  h1="Christmas Hat Red Santa: Price and How to Get It on Roblox",
  lede="This fluffy red Santa hat from the Chibi Couture group costs 95 Robux and has more than 27,000 favorites, a holiday pick for December.",
  extra_rows=[("Item ID", "72173440970233"), ("Creator", "Chibi Couture (group)"), ("Released", "October 22, 2025")],
  about=[
   "The full listing name is much longer, Christmas Hat Red Santa Holiday New Year Natal plus an emoji, because creators pack keywords into names to be found in search. We shorten it here. It is a hat accessory made by the verified group Chibi Couture and put on sale on October 22, 2025.",
   "It is not made by Roblox. It is a UGC item, which means a community creator made it and sets the price, so it can change. More than 27,000 players have favorited it. It is a red cap with a thick white fur trim and a pom-pom, the classic Santa look.",
  ],
  steps=[
   ("Open the listing.", "Press the Marketplace button on this page. The creator should be Chibi Couture with the verified badge."),
   ("Check the cost.", "It should show 95 Robux. Similar Santa hats from other creators cost the same or less, so compare a few before you pay."),
   ("Buy it.", "Press Buy and read the confirmation screen. You need 95 Robux in your balance."),
   ("Wear it.", "In the Avatar Editor, open Accessories, then Hats, and select the Christmas Hat Red Santa. Take off other hats first."),
  ],
  tips=[
   "Santa hats are cheap and plentiful, and a free beanie or hair item could do the same job if you are watching your Robux.",
   "Hats from other creators can sit differently on the head. Preview your avatar in the editor before you save the outfit.",
  ],
  faq=[
   ("How much is the Christmas Hat Red Santa?", f"95 Robux on {CK}, on sale from the Chibi Couture group. Creators can change the price."),
   ("Who made the Christmas Hat Red Santa?", "Chibi Couture, a verified community group, not Roblox itself."),
   ("When did it come out?", "October 22, 2025, according to Roblox and RoRadar."),
  ],
  sources=[
   ("Christmas Hat Red Santa Holiday New Year Natal (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/catalog/72173440970233/Christmas-Hat-Red-Santa-Holiday-New-Year-Natal", "ID, creator Chibi Couture, price 95, on sale, created October 22, 2025, favorites about 27,000"),
   ("Christmas Hat Red Santa Holiday New Year Natal (RoRadar)", "https://roradar.info/ugc/72173440970233", "price 95, favorites 27K, released October 22, 2025, creator, head accessory"),
  ],
 ),
 # ------------------------------------------------------------------ LIMITED
 dict(
  key="the-classic-roblox-fedora", name="The Classic ROBLOX Fedora", kind="limited", rid=1029025, itype="Asset", type_label="Hat (Limited)",
  roblox_url=_a(1029025, "The-Classic-ROBLOX-Fedora"), creator="Roblox",
  rap=471797, value=None, value_text="430,000 to 475,000", value_disputed=True, value_label="Value (sites disagree)",
  price_label="Limited: RAP 471,797", badge="RAP 472K", status="Off sale: resale only",
  title="The Classic ROBLOX Fedora: RAP, Value and How to Buy",
  desc="The Classic ROBLOX Fedora is a 2007 Limited hat with a RAP of 471,797 Robux and Amazing demand on most trade sites. See its value and how to buy one. Read more!",
  h1="The Classic ROBLOX Fedora: RAP, Value and How to Get It on Roblox",
  lede="The Classic ROBLOX Fedora is a plain black hat from 2007 that has become a well-traded Limited. Its RAP is 471,797 Robux, and most trading sites rate its demand as Amazing.",
  extra_rows=[("Item ID", "1029025"), ("Released", "May 31, 2007"), ("Original price", "900 Robux")],
  value_note="RAP is Roblox\u2019s own number. On December 12, 2026 Roblox\u2019s resale data, Rolimons, BloxOP, CyberVu and RBXInvest all showed 471,797, while RoTrades was a little lower at 468,701. Value is where trading sites split: Rolimons and BloxOP said 460,000, RoTrades said 430,000 and Rotility said 475,000. No figure has a majority, so we mark value as disputed and show the range. The cheapest listing was about 499,000 Robux on Roblox and changes through the day.",
  about=[
   "The Classic ROBLOX Fedora is a black felt hat with no band, and it dates back to May 31, 2007, so it is one of the earliest hats Roblox ever sold. Roblox first sold it for 900 Robux. It later turned into a Limited, and now it can only be bought from other players or won in a trade.",
   "Demand is the reason it earns a place here. Rolimons, BloxOP and Rotility all rate it Amazing, the top demand level, and sale counts for the past month came to between 24 and 26 on two trackers. Only RoTrades calls demand Normal. Its RAP, meanwhile, is close to half a million Robux, so it is a serious purchase.",
  ],
  steps=[
   ("Know what it should cost.", "Look at the RAP, 471,797 Robux when we checked, and the cheapest listing on the item page, which was about 499,000. Treat RAP as a guide, not a fixed price."),
   ("Open the official item page.", "Use the Marketplace button on this page. The creator should be Roblox and the item should carry the Limited label."),
   ("Compare the sellers.", "Check the lowest few listings and read the confirmation screen before you buy anything."),
   ("Consider a trade.", "Owners of other valuable Limiteds can offer a trade through Roblox\u2019s official Trade feature. Read Roblox\u2019s Trading on Roblox page first."),
  ],
  tips=[
   "Double-check the exact name and ID. Other creators sell cheap fedoras with similar names, and those are not the real Limited.",
   "Never pay for a Limited outside Roblox or send an item first on trust. Roblox cannot reverse trades or recover items lost in deals made elsewhere.",
  ],
  faq=[
   ("How much is The Classic ROBLOX Fedora worth?", f"On {CK} its RAP was 471,797 Robux. Trading sites put its value between 430,000 and 475,000, and they disagree."),
   ("Can I buy The Classic ROBLOX Fedora from Roblox?", "No. Roblox stopped selling it. You can only buy it from a player\u2019s resale listing or trade for it."),
   ("Is demand high for the Classic Fedora?", "Most trading sites say so. Rolimons, BloxOP and Rotility rate it Amazing, while RoTrades rates it Normal."),
  ],
  sources=[
   ("The Classic ROBLOX Fedora (Roblox Marketplace and Roblox catalog and resale data)", "https://www.roblox.com/catalog/1029025/The-Classic-ROBLOX-Fedora", "ID, creator, Limited, off sale, original price 900, RAP 471,797, lowest listing"),
   ("The Classic ROBLOX Fedora (Rolimons)", "https://www.rolimons.com/item/1029025", "RAP 471,797, value 460,000, demand Amazing"),
   ("The Classic ROBLOX Fedora (RoTrades)", "https://rotrades.com/items/1029025", "RAP 468,701, value 430,000, demand Normal"),
   ("The Classic ROBLOX Fedora value, RAP and price history (BloxOP)", "https://bloxop.com/items/the-classic-roblox-fedora-1029025", "RAP 471,797, value 460,000, demand Amazing, best price"),
   ("The Classic ROBLOX Fedora value, RAP and price history (Rotility)", "https://rotility.com/item/1029025", "released May 31, 2007, value 475,000, demand Amazing"),
   ("The Classic ROBLOX Fedora: RAP price and history (CyberVu)", "https://cybervu.net/roblox/limiteds/1029025", "RAP 471,797, lowest price, 26 sales in 30 days"),
   ("The Classic ROBLOX Fedora price and value (RBXInvest)", "https://rbxinvest.com/item/1029025", "RAP 471,797, original price 900, created May 31, 2007, 24 sales in 30 days"),
   ("Catalog:The Classic ROBLOX Fedora (Roblox Wiki)", "https://robloxs.wiki/wiki/catalog/the-classic-roblox-fedora/", "published May 31, 2007, 900 Robux original price, Limited"),
  ],
 ),
]
