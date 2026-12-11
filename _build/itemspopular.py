"""Third batch of Roblox item pages: items that are popular right now (data only; rendered by itempageslib.py).

Popularity came from Roblox's own Marketplace sorts (best selling and most favorited, read December 11, 2026) and the
favorite counts Roblox publishes, then each item was matched against at least one independent source. Prices,
IDs, status and RAP were read from Roblox's catalog and resale-data endpoints on December 11, 2026 and matched on
trading and wiki sites. Copy is our own wording."""
CK = "December 11, 2026"
CK_ISO = "2026-12-11"
MOD_TZ = "2026-12-11T08:20:00-05:00"
PUB_TZ = "2026-12-11T08:20:00-05:00"


def _a(n, slug):
    return f"https://www.roblox.com/catalog/{n}/{slug}"


def _b(n, slug):
    return f"https://www.roblox.com/bundles/{n}/{slug}"


POPULAR = [
 # ------------------------------------------------------------------ FREE
 dict(
  key="true-blue-hair", name="True Blue Hair", kind="free", rid=451221329, itype="Asset", type_label="Hair accessory",
  roblox_url=_a(451221329, "True-Blue-Hair"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="True Blue Hair Roblox: How to Get the Free Blue Hair",
  desc="True Blue Hair is a free navy blue hairstyle made by Roblox and loved by over 2.4 million players. See its item ID and how to get it for 0 Robux. Get it now!",
  h1="True Blue Hair: How to Get the Free Blue Hairstyle on Roblox",
  lede="True Blue Hair is a swept-back hairstyle in deep navy blue, made by Roblox and priced at 0 Robux. More than 2.4 million players have favorited it.",
  extra_rows=[("Item ID", "451221329"), ("Released", "2016")],
  about=[
   "True Blue Hair is a wavy, swept-back style in a dark navy shade. Roblox released it in 2016, and the Marketplace description is a small pun on the phrase it is named after: \u201cI like you best because you\u2019re true blue.\u201d It is a single hair accessory, so it sits on whatever head and body you already wear.",
   "People pick it for the color. Navy goes with nearly everything, from a plain hoodie to a bright costume, and it makes a free avatar look planned instead of random. Its favorite count is above 2.4 million, which makes it one of the most-liked free hairstyles Roblox sells.",
  ],
  steps=[
   ("Open the real listing.", "Press the Marketplace button in the box on this page, or search for True Blue Hair and set the creator filter to Roblox."),
   ("Look at the price.", "It should read Free and the creator should be Roblox. Other creators sell similar blue hair for Robux, so a quick glance saves you a mistake."),
   ("Press Get.", "Confirm the pop-up. The hair is added to your inventory and nothing is taken from your balance."),
   ("Wear it.", "Open the Avatar Editor, choose Hair, and select True Blue Hair. Remove your current hair first if the two overlap."),
  ],
  tips=[
   "Blue hair stands out most against light or neutral clothes. A white or gray top lets the color do the work.",
   "Saving the finished look as an outfit means you can swap back to it after trying other hairstyles.",
  ],
  faq=[
   ("Is True Blue Hair free?", f"Yes. On {CK} it cost 0 Robux and was on sale from Roblox. A price can change at any time, so check the item page before you press Get."),
   ("What is the True Blue Hair item ID?", "The ID is 451221329. It is the number in the item\u2019s Marketplace address, not a code you type into a game."),
   ("Is True Blue Hair a Limited?", "No. It is an ordinary Marketplace item, so it has no copy limit and cannot be traded or resold."),
  ],
  sources=[
   ("True Blue Hair (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/catalog/451221329/True-Blue-Hair", "name, ID, creator, price 0, on sale, not Limited, favorites"),
   ("Catalog:True Blue Hair (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/true-blue-hair/", "free, hair accessory, 2016, favorites, description"),
   ("True Blue Hair: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/hairstyles/true-blue-hair", "free, asset ID, how to claim, 2016"),
   ("True Blue Hair price and history (RoVitals)", "https://rovitals.com/marketplace/asset/451221329", "price R$ 0, favorites 2.47 million"),
  ],
 ),
 dict(
  key="orange-beanie-with-black-hair", name="Orange Beanie with Black Hair", kind="free", rid=1103003368, itype="Asset", type_label="Hair accessory",
  roblox_url=_a(1103003368, "Orange-Beanie-with-Black-Hair"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Orange Beanie with Black Hair Roblox: Free Item Guide",
  desc="Orange Beanie with Black Hair is a free Roblox accessory with long black hair and a Halloween-orange beanie. See the item ID and how to claim it. Get yours!",
  h1="Orange Beanie with Black Hair: How to Get It Free on Roblox",
  lede="This free Roblox accessory combines a bright orange beanie with long black hair in a single piece. It costs 0 Robux and has over 2.3 million favorites.",
  extra_rows=[("Item ID", "1103003368"), ("Released", "October 2017")],
  about=[
   "Orange Beanie with Black Hair is exactly what the name says: a slouchy orange knit cap with a curtain of straight black hair coming out from under it. Because both parts are one accessory, you wear it as a single hair item and do not need a separate hat slot.",
   "Roblox gave it a seasonal description, \u201cShe doesn\u2019t need a reason to love the Halloween season,\u201d and it first appeared in October 2017. It has stuck around ever since, and the favorite count has passed 2.3 million. A bold orange against black is also an easy way to get a fall or Halloween avatar without spending anything.",
  ],
  steps=[
   ("Find the Roblox listing.", "Use the Marketplace button on this page, or search for the item by name and filter the creator to Roblox."),
   ("Confirm the details.", "The creator should be Roblox and the price should say Free. If a Robux price shows, you have opened a look-alike."),
   ("Press Get.", "After you confirm, the accessory lands in your inventory at no cost."),
   ("Put it on.", "Go to the Avatar Editor, open Hair, and pick Orange Beanie with Black Hair. Take off any other hair first so the two do not clip together."),
  ],
  tips=[
   "Dark clothes make the orange pop. Black or charcoal outfits are the easiest match.",
   "Want the Halloween look all year? Add a free jacket or a pair of dark pants and the outfit still costs nothing.",
  ],
  faq=[
   ("Is the Orange Beanie with Black Hair free?", f"Yes. On {CK} it was listed at 0 Robux, sold by Roblox and on sale."),
   ("What is the item ID for Orange Beanie with Black Hair?", "It is 1103003368, the number you see in the item\u2019s Marketplace link. It is not a promo code."),
   ("Do I need a code to get it?", "No code and no game quest are involved. You press Get on the Marketplace page while it is free."),
  ],
  sources=[
   ("Orange Beanie with Black Hair (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/catalog/1103003368/Orange-Beanie-with-Black-Hair", "name, ID, creator, price 0, on sale, description, favorites"),
   ("Catalog:Orange Beanie with Black Hair (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/orange-beanie-with-black-hair/", "free, hair accessory, October 2017, favorites"),
   ("Orange Beanie with Black Hair: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/hairstyles/orange-beanie-with-black-hair", "asset ID, October 2017, how to claim"),
   ("Orange Beanie with Black Hair price and history (RoVitals)", "https://rovitals.com/marketplace/asset/1103003368", "price R$ 0, description, favorites 2.37 million"),
  ],
 ),
 dict(
  key="salute", name="Salute", kind="free", rid=3360689775, itype="Asset", type_label="Emote",
  roblox_url=_a(3360689775, "Salute"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Salute Emote Roblox: How to Get the Free /e salute",
  desc="The Salute emote is a free Roblox emote you trigger with /e salute or the emote menu. See its item ID and how to equip it in a few steps. Get it today!",
  h1="Salute Emote: How to Get the Free /e salute on Roblox",
  lede="Salute is a free emote from Roblox that makes your avatar snap a quick salute. It has been in the Marketplace since June 2019 and has over 1.7 million favorites.",
  extra_rows=[("Item ID", "3360689775"), ("Released", "June 24, 2019"), ("Chat command", "/e salute")],
  about=[
   "Salute is one of the first wave of emotes Roblox launched in 2019, alongside Stadium, Tilt, Hello, Point and Shrug. Most of that first wave was free, and Salute is still free today, which helps explain why so many players own it.",
   "An emote is a short animation you trigger on demand, unlike an animation pack that changes how you walk. Salute is useful in roleplay and military-style games, for greeting a friend, or as a joke when someone gives you an order. Roblox lets you keep up to eight emotes on your avatar at a time, so a free one like this is an easy slot to fill.",
  ],
  steps=[
   ("Open the Salute page.", "Use the Marketplace button in the box on this page, or search for Salute and set the creator to Roblox."),
   ("Check that it is free.", "The page should show Free and Roblox as the creator. Press Get and confirm."),
   ("Equip it.", "In the Avatar Editor, open the Emotes section and drop Salute into one of your emote slots."),
   ("Use it in a game.", "Open the emote menu and pick Salute, or type /e salute in chat. Owning the emote is enough for the chat command, even if it is not equipped."),
  ],
  tips=[
   "Put the emotes you use most in the first slots so they are quick to reach in the middle of a match.",
   "Pair Salute with Stadium or Hello for a free set of greetings that costs nothing.",
  ],
  faq=[
   ("Is the Salute emote free?", f"Yes. On {CK} it was on sale for 0 Robux, sold by Roblox."),
   ("How do I do the Salute emote?", "Type /e salute in chat, or open the emote menu and choose Salute after you have claimed it."),
   ("What is the Salute item ID?", "The ID is 3360689775. It identifies the Marketplace item and is not something you redeem."),
  ],
  sources=[
   ("Salute (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/catalog/3360689775/Salute", "name, ID, creator, price 0, on sale, release date, favorites"),
   ("Expanding Emotes: More Animations, More Fun (Roblox Newsroom)", "https://about.roblox.com/newsroom/2019/08/expanding-emotes-more-animations-more-fun", "first wave of emotes, /e salute, emote menu, eight slots"),
   ("Salute: How to Get and Information (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/emotes/salute", "release date, asset ID, how to claim"),
   ("Salute Roblox ID code (RobloxID)", "https://robloxid.com/animation/salute-3360689775/", "price free, creator Roblox, favorites 1.78 million"),
   ("Salute Emote (Bloxed.gg)", "https://bloxed.gg/emotes/salute", "/e salute command, claim first, free"),
  ],
 ),
 # ------------------------------------------------------------------ PAID
 dict(
  key="stylish-animation-pack", name="Stylish Animation Pack", kind="paid", rid=83, itype="Bundle", type_label="Animation pack",
  roblox_url=_b(83, "Stylish-Animation-Pack"), creator="Roblox", price_label="300 Robux", badge="R$ 300", status="On sale",
  title="Stylish Animation Pack Roblox: Price and How to Get It",
  desc="The Stylish Animation Pack costs 300 Robux and has over 3.6 million favorites. See its seven animations, R15 needs and how to buy and equip it. Read the guide!",
  h1="Stylish Animation Pack: Price and How to Get It on Roblox",
  lede="The Stylish Animation Pack gives an R15 avatar a fresh set of everyday movements. Roblox sells it for 300 Robux, and more than 3.6 million players have favorited it.",
  extra_rows=[("Bundle ID", "83"), ("Includes", "Idle, walk, run, jump, fall, climb, swim"), ("Needs", "R15 avatar")],
  about=[
   "This is one of Roblox\u2019s long-running animation packs, and its favorite count is above 3.6 million, which puts it among the most-liked items in the whole Marketplace. The pack replaces all seven of your basic movements: standing still, walking, running, jumping, falling, climbing and swimming.",
   "Roblox\u2019s own description calls it \u201cstylish, yet practical.\u201d It only works on R15 avatars, because the older R6 body has a different set of joints. Some older sites still list a price of 80 Robux, but Roblox charges 300 today.",
  ],
  steps=[
   ("Check your avatar type.", "The pack needs an R15 avatar. In the Avatar Editor, look at your body type and switch to R15 if you are on R6."),
   ("Open the bundle page.", "Use the Marketplace button on this page. Confirm the creator is Roblox and that you have the bundle, not a single animation."),
   ("Buy it for 300 Robux.", "Press Buy, check the amount on the confirmation screen and approve it."),
   ("Equip the animations.", "In the Avatar Editor, open Animations and choose the Stylish option for each slot, or just the ones you like."),
  ],
  tips=[
   "You do not have to use all seven. Many players keep the Stylish walk and run and leave the rest on another pack.",
   "Games with their own movement systems may ignore your pack, so test it somewhere that uses regular avatar animations.",
  ],
  faq=[
   ("How much is the Stylish Animation Pack?", f"300 Robux on {CK}, sold by Roblox and on sale."),
   ("Does the Stylish Animation Pack work on R6?", "No. The pack is built for R15 bodies only, so switch your avatar to R15 first."),
   ("What animations does it change?", "Seven: idle, walk, run, jump, fall, climb and swim."),
  ],
  sources=[
   ("Stylish Animation Pack (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/bundles/83/Stylish-Animation-Pack", "ID, creator, price 300, on sale, seven animations, R15 note, favorites"),
   ("Catalog:Stylish Animation Pack (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/stylish-animation-pack/", "price 300, original price 80, R15 animation pack"),
   ("Stylish Animation Pack Roblox ID code (RobloxID)", "https://robloxid.com/animation/stylish-animation-pack-83/", "bundle ID 83, older price 80, favorites 3.2 million"),
   ("Roblox Animation Pack and Bundle IDs (Bloxodes)", "https://bloxodes.com/catalog/roblox-items-and-bundles/roblox-animations", "price 300, favorites 3.6 million"),
  ],
 ),
 dict(
  key="robloxian-2-0", name="Robloxian 2.0", kind="paid", rid=311, itype="Bundle", type_label="Avatar bundle (body)",
  roblox_url=_b(311, "Robloxian-2-0"), creator="Roblox", price_label="175 Robux", badge="R$ 175", status="On sale",
  title="Robloxian 2.0 Roblox: Price and How to Get the Bundle",
  desc="Robloxian 2.0 is the classic Roblox body package, now 175 Robux, with over 2.5 million favorites. See what is inside and how to buy and wear it. Read more!",
  h1="Robloxian 2.0: Price and How to Get the Classic Body on Roblox",
  lede="Robloxian 2.0 is the first official Roblox body package, released in 2010. It still sells for 175 Robux and has more than 2.5 million favorites.",
  extra_rows=[("Bundle ID", "311"), ("Released", "2010"), ("Includes", "Torso, both arms, both legs")],
  about=[
   "Robloxian 2.0 is a set of body parts: one torso, two arms and two legs. Roblox describes it as the first official body package, and it came out in 2010. It gives your avatar a slimmer build than the default blocky one.",
   "Newer bodies have come and gone since, but this one keeps its audience. More than 2.5 million players have favorited it, and it suits classic or retro outfits. It is not free, so it sits with the other paid bundles, at 175 Robux.",
  ],
  steps=[
   ("Open the bundle.", "Press the Marketplace button on this page. Make sure the creator is Roblox and the name is exactly Robloxian 2.0."),
   ("Check your balance.", "You need 175 Robux. If your balance is short, add Robux through Roblox itself rather than a third-party site."),
   ("Buy it.", "Press Buy and read the confirmation screen before you approve."),
   ("Wear the parts.", "In the Avatar Editor, open Head & Body and choose the Robloxian 2.0 pieces. You can wear all five or only the ones you want."),
  ],
  tips=[
   "Classic bodies pair well with simple shirts and pants. A free outfit from our items list can complete the look.",
   "Because the pieces are separate, you can mix Robloxian 2.0 arms with other legs if you like an uneven build.",
  ],
  faq=[
   ("How much is Robloxian 2.0?", f"175 Robux when we checked on {CK}. It was on sale from Roblox."),
   ("What is in the Robloxian 2.0 bundle?", "A torso, a left and right arm, and a left and right leg."),
   ("Is Robloxian 2.0 a Limited?", "No. It is a normal bundle, so it cannot be resold or traded and Roblox does not run out of copies."),
  ],
  sources=[
   ("Robloxian 2.0 (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/bundles/311/Robloxian-2-0", "ID, creator, price 175, on sale, five body parts, description, favorites"),
   ("Catalog:Robloxian 2.0 (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/robloxian-20/", "price 175, 2010 release, first body package, favorites"),
   ("Robloxian 2.0, bundle ID 311 (rblxdb)", "https://rblxdb.com/bundles/robloxian-2-0-311", "price 175 Robux, bundle ID 311, six items inside"),
   ("Avatar (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Avatar", "introduced in 2010 as a package, price 175"),
  ],
 ),
 # ------------------------------------------------------------------ OFF SALE / RESALE
 dict(
  key="super-super-happy-face", name="Super Super Happy Face", kind="limited", rid=494291269, itype="Asset", type_label="Face (Limited U)",
  roblox_url=_b(158380697314856, "Super-Super-Happy-Face"), creator="Roblox",
  rap=85430, value=None, value_text="55,000 to 100,000", value_disputed=True, value_label="Value (sites disagree)",
  price_label="Limited U: RAP 85,430", badge="RAP 85,430", status="Off sale: resale only",
  title="Super Super Happy Face Roblox: RAP and How to Get It",
  desc="Super Super Happy Face is a famous Roblox Limited face with a RAP near 85,430 Robux. See its value, history and how players buy one. Read the guide now!",
  h1="Super Super Happy Face: RAP, Value and How to Get It on Roblox",
  lede="Super Super Happy Face is a grinning Limited U face that Roblox sold for 100 Robux in 2016. Today the only way to own one is to buy it from another player.",
  extra_rows=[("Item ID", "494291269"), ("Bundle ID", "158380697314856"), ("Released", "September 2016"), ("Original price", "100 Robux")],
  value_note="RAP is Roblox\u2019s own number, and on December 11, 2026 Roblox\u2019s resale data and Rolimons both showed 85,430. RoTrades (86,154) and Rotility (86,033) were a little different, most likely because they update at other times. Value is a trading-site estimate and the sites do not agree: Rolimons and RoUtility said 90,000, Bloxed.gg said 100,000 and RoTrades said 55,000. With no clear majority we mark it disputed and show the whole range. The cheapest listing moves all day, so open the item page for the live number.",
  about=[
   "Super Super Happy Face is a wide-open smile with squinting eyes and pink blush marks. Roblox released it in September 2016 for 100 Robux, and Roblox no longer sells it. Roblox now lists it as a dynamic head bundle, but collectors still know it by the old face ID, 494291269.",
   "It is one of the best-known faces in the Marketplace. Its old classic-face listing had more than three million favorites. The price has drifted over recent months, which is normal for a Limited: owners price against the RAP, and a few large sales can nudge it up or down.",
  ],
  steps=[
   ("Check the going rate first.", "Open the item page and compare the RAP, which was about 85,430 Robux when we looked, with the cheapest listing. A price far above or below the RAP deserves a second look."),
   ("Use the official bundle page.", "Press the Marketplace button on this page. The creator is Roblox and the item carries the Limited U label."),
   ("Buy from the resellers list.", "Scroll to the sellers section, pick a listing you are happy with and confirm it. Roblox moves the Robux and the face for you."),
   ("Or trade for it.", "If you own other Limiteds, you can offer them in a trade through Roblox\u2019s own Trade feature. Roblox\u2019s Trading on Roblox page explains who can trade."),
  ],
  tips=[
   "Dynamic heads can move, so if you use it you also get its mood animation. That is a good reason to test it in the Avatar Editor before you decide it fits your style.",
   "Be wary of anyone offering a \u201cfree\u201d or very cheap one off-site. The real face only changes hands through Roblox\u2019s resale and trade tools.",
  ],
  faq=[
   ("How much is Super Super Happy Face worth?", f"On {CK} its RAP was 85,430 Robux on Roblox and Rolimons. Trading sites disagree on its value, with estimates from 55,000 to 100,000."),
   ("Can I buy Super Super Happy Face from Roblox?", "No. Roblox no longer sells it. You buy it from another player\u2019s resale listing or get it in a trade."),
   ("What was Super Super Happy Face\u2019s original price?", "Roblox sold it for 100 Robux when it released in September 2016."),
  ],
  sources=[
   ("Super Super Happy Face (Roblox Marketplace and Roblox catalog and resale data)", "https://www.roblox.com/bundles/158380697314856/Super-Super-Happy-Face", "IDs, creator, Limited U, off sale, original price 100, RAP 85,430"),
   ("Super Super Happy Face (Rolimons)", "https://www.rolimons.com/bundle/158380697314856", "RAP 85,430, value 90,000, dynamic head"),
   ("Super Super Happy Face (RoUtility)", "https://routility.io/catalog/494291269", "RAP 85,430, value 90,000"),
   ("Super Super Happy Face (RoTrades)", "https://rotrades.com/items/494291269", "RAP 86,154, value 55,000"),
   ("Catalog:Super Super Happy Face (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/super-super-happy-face/", "limited unique, 2016, original price 100, both IDs"),
   ("Super Super Happy Face (Bloxed.gg)", "https://bloxed.gg/items/super-super-happy-face-494291269", "value 100,000, RAP"),
  ],
 ),
 dict(
  key="sparkle-time-fedora", name="Sparkle Time Fedora", kind="limited", rid=1285307, itype="Asset", type_label="Hat (Limited)",
  roblox_url=_a(1285307, "Sparkle-Time-Fedora"), creator="Roblox",
  rap=3085652, value=None, value_text="2,500,000 to 2,700,000", value_disputed=True, value_label="Value (sites disagree)",
  price_label="Limited: RAP 3,085,652", badge="RAP 3.1M", status="Off sale: resale only",
  title="Sparkle Time Fedora Roblox: RAP, Value and How to Get It",
  desc="Sparkle Time Fedora is an iconic Roblox Limited hat from 2007 with a RAP of 3,085,652 Robux. See its value, history and how players get one. Read the guide!",
  h1="Sparkle Time Fedora: RAP, Value and How to Get It on Roblox",
  lede="The Sparkle Time Fedora is a glittering gold hat from 2007 and the hat that gave a whole family of Limiteds its name. Only 765 copies exist, and every one is owned by a player.",
  extra_rows=[("Item ID", "1285307"), ("Released", "December 23, 2007"), ("Copies", "765")],
  value_note="RAP is Roblox\u2019s number, and on December 11, 2026 Roblox\u2019s resale data, Rolimons and RoTrades all showed 3,085,652. Value is where the trading sites split. Rolimons and BloxOP said 2,500,000, while RoTrades and RoUtility said 2,700,000. Neither figure has a majority, so we mark value as disputed and show both ends. Check the cheapest listing on the item page, because it changes through the day.",
  about=[
   "The Sparkle Time Fedora is a pale gold fedora with a silver band and a shiny, faceted finish. Roblox released it on December 23, 2007, and and it is now a Limited with only 765 copies. That tiny supply and its age help explain the high demand that both Rolimons and RoTrades report.",
   "It also started a series. Later Sparkle Time Fedoras in other colors, such as purple, red and teal, are separate Limiteds with their own prices, but the original gold one is the reference point. Both Rolimons and RoTrades rate its demand as high, and the RAP of roughly 3.1 million Robux makes it a top-end item rather than a casual purchase.",
  ],
  steps=[
   ("Know what it should cost.", "Look at the RAP, about 3,085,652 Robux when we checked, and the cheapest listing on the item page. Treat the RAP as a guide, not a fixed price."),
   ("Open the official item page.", "Use the Marketplace button on this page. The creator should be Roblox and the item should show the Limited tag."),
   ("Check the resellers.", "With only 765 copies, there are often just a few sellers. Compare the cheapest ones and read the confirmation screen before you buy."),
   ("Consider a trade.", "Owners of other valuable Limiteds can offer a trade through Roblox\u2019s official Trade feature. Read Roblox\u2019s Trading on Roblox page first."),
  ],
  tips=[
   "At this price, double-check the item name and ID. Other creators sell cheap hats with similar names, and those are not the real Limited.",
   "Never pay for a Limited outside Roblox or send an item first on trust. Roblox cannot reverse trades or recover items lost in deals made elsewhere.",
  ],
  faq=[
   ("How much is the Sparkle Time Fedora worth?", f"On {CK} its RAP was 3,085,652 Robux. Trading sites put its value between 2,500,000 and 2,700,000, and they disagree."),
   ("How many Sparkle Time Fedoras exist?", "765 copies, according to the Roblox Wiki, Rotility and CyberVu."),
   ("Can I buy the Sparkle Time Fedora from Roblox?", "No. Roblox stopped selling it long ago. You can only buy it from a player\u2019s resale listing or trade for it."),
  ],
  sources=[
   ("Sparkle Time Fedora (Roblox Marketplace and Roblox catalog and resale data)", "https://www.roblox.com/catalog/1285307/Sparkle-Time-Fedora", "ID, creator, Limited, off sale, release date, RAP 3,085,652"),
   ("Sparkle Time Fedora (Rolimons)", "https://www.rolimons.com/item/1285307", "RAP 3,085,652, value 2,500,000, demand high"),
   ("Sparkle Time Fedora (RoTrades)", "https://rotrades.com/items/1285307", "RAP 3,085,652, value 2,700,000, demand high"),
   ("Sparkle Time Fedora value (RoUtility)", "https://routility.io/catalog/1285307", "RAP, value 2,700,000"),
   ("Sparkle Time Fedora value, RAP and price history (BloxOP)", "https://bloxop.com/items/sparkle-time-fedora-1285307", "RAP, value 2,500,000, demand high"),
   ("Catalog:Sparkle Time Fedora (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/sparkle-time-fedora/", "release date December 23, 2007, 765 copies, Limited"),
   ("Sparkle Time Fedora: RAP price and history (CyberVu)", "https://cybervu.net/roblox/limiteds/1285307", "RAP 3,085,652, 765 units"),
  ],
 ),
 dict(
  key="headless-horseman", name="Headless Horseman", kind="offsale", rid=201, itype="Bundle", type_label="Avatar bundle (body)",
  roblox_url=_b(201, "Headless-Horseman"), creator="Roblox", price_label="Off sale (last price 31,000 Robux)", badge="Off sale",
  status="Off sale since November 3, 2026", last_price="31,000 Robux",
  title="Headless Horseman Roblox: Price and When It Returns",
  desc="Headless Horseman is the 31,000 Robux Roblox bundle that returns each Halloween. See why it is off sale now, what it includes and how to buy it. Read more!",
  h1="Headless Horseman: Price and When It Comes Back on Roblox",
  lede="Headless Horseman is the bundle behind the famous headless look. Roblox sells it for 31,000 Robux around Halloween, and right now it is off sale.",
  extra_rows=[("Bundle ID", "201"), ("Last price", "31,000 Robux"), ("2026 sale", "October 1 to November 3"), ("Limited?", "No (cannot be resold)")],
  explain=[
   "Off sale means Roblox has stopped selling the item for now. The Buy button is gone from the page, even though the item and its price are still listed. Nothing is wrong with your account, and there is nothing to unlock.",
   "Headless Horseman is not a Limited, so owners cannot resell or trade it. That is the big difference from items like Valkyrie Helm. Nobody can sell you a copy, and any seller offering one is either scamming you or selling a look-alike.",
   "Roblox does not announce return dates. The bundle has come back around Halloween in recent years and left again in the first days of November, but that is a pattern, not a promise. Check the item page each autumn.",
  ],
  about=[
   "Headless Horseman is a full body bundle from Roblox that includes the Headless Head, the thing most people want, plus a torso, arms, legs, a new head and a mood animation. Equip the head and your avatar looks like it has none, which is why the look is so recognizable in games and videos.",
   "It is a seasonal item. In 2026 Roblox put it on sale on October 1 at 31,000 Robux and took it off sale on November 3, 2026. Players with Roblox Plus got a discount of 10 percent, or 20 percent after three months in a row. If you missed it, the next chance is most likely the following autumn.",
  ],
  steps=[
   ("Open the official bundle page.", "Use the Marketplace button on this page. The creator should be Roblox and the bundle ID should be 201."),
   ("Check whether it is on sale.", f"On {CK} the page showed it off sale. When it returns, the page shows 31,000 Robux and a Buy button."),
   ("Be ready with Robux.", "If you want it, save the 31,000 Robux ahead of time, because it has historically stayed on sale for about a month."),
   ("Buy only from Roblox.", "When it is on sale, press Buy on the official page and read the confirmation. Avoid look-alike items from other creators with the same name."),
  ],
  tips=[
   "If you want the look for less, search for headless-style accessories from other creators and compare them carefully. They are not the real bundle, and they do not carry its price tag.",
   "Roblox Plus members pay less for avatar items, so the discount can matter at this price. Check the final price on the confirmation screen.",
  ],
  faq=[
   ("How much is the Headless Horseman bundle?", "31,000 Robux. It is off sale at the moment, so you cannot buy it until Roblox puts it back."),
   ("When does Headless Horseman come back?", "Roblox has put it on sale around Halloween most years, from about October 1, but it gives no date in advance."),
   ("Can I get Headless Horseman from another player?", "No. It is not a Limited, so it cannot be traded or resold."),
  ],
  sources=[
   ("Headless Horseman (Roblox Marketplace and Roblox catalog data)", "https://www.roblox.com/bundles/201/Headless-Horseman", "ID, creator, price 31,000, off sale, not Limited, contents"),
   ("Headless Horseman on Roblox in 2026: price, dates and IDs (Endgame Tools)", "https://endgametools.com/en/roblox/news/roblox-headless-horseman", "2026 dates, yearly pattern, Plus discount, not tradable"),
   ("Headless Horseman Roblox 2026: Price and Off-Sale Date (ClaimCodes)", "https://claimcodes.gg/blog/headless-horseman-roblox/", "31,000 price, off sale November 3, Plus discount, not tradable"),
   ("Roblox Headless Horseman bundle: Price and how to get it (The Spike)", "https://www.thespike.gg/roblox/beginner-guides/headless-horseman", "price, October 1 return, Plus discount, bundle ID 201"),
   ("Headless Horseman (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Catalog:Headless_Horseman", "original price 31,000, ID 201"),
  ],
 ),
]
