"""Roblox item pages (roblox-item-<slug>.html) and the item card grid on roblox-items.html.

Every price, ID, creator and on-sale status was read from Roblox's own catalog/economy data on December 10, 2026
and confirmed by at least one independent source (listed per item in "sources" and on each page).
Limited RAP/value numbers come from Rolimons and are cross-checked with Roblox and another tracker.
Prices change: each page says "Price checked December 10, 2026"."""
import html as _h
import re

CHECKED_ISO = "2026-12-10"
CHECKED_HUMAN = "December 10, 2026"
MODIFIED_TZ = "2026-12-10T23:30:00-05:00"
PUBLISHED_TZ = "2026-12-09T21:30:00-05:00"      # first batch (six pages)
PUBLISHED_TZ_2 = "2026-12-10T23:30:00-05:00"    # second batch (free items)


def esc(s):
    return _h.escape(str(s), quote=True)


def rbx(n):
    return f"{n:,}"


# Each item: kind is "free", "paid" or "limited". "rows" feed the infobox. Prose fields are our own words.
ITEMS = [
 dict(
  key="pal-hair", name="Pal Hair", kind="free", rid=63690008, itype="Asset", type_label="Hair accessory",
  roblox_url="https://www.roblox.com/catalog/63690008/Pal-Hair", creator="Roblox", price_label="Free",
  badge="Free", status="On sale (free)",
  title="Pal Hair Roblox: How to Get the Free Bacon Hair",
  desc="Pal Hair is the free Roblox hair players call bacon hair. See its price, item ID and the quick steps to add it to your avatar for 0 Robux. Get it now!",
  h1="Pal Hair: How to Get the Free \u201cBacon Hair\u201d on Roblox",
  lede="Pal Hair is the messy, layered hairstyle that gave Roblox the word \u201cbacon.\u201d It is made by Roblox, it costs nothing, and it takes about a minute to add to your avatar.",
  extra_rows=[("Item ID", "63690008"), ("Released", "October 14, 2011")],
  about=[
   "If you have spent any time on Roblox, you have seen Pal Hair. Its layered strands look a bit like strips of bacon, so players nicknamed anyone wearing it a \u201cbacon hair.\u201d For years it came on new avatars by default, which is why the nickname stuck to brand-new players in particular.",
   "Today the joke has flipped. Plenty of experienced players wear Pal Hair on purpose, either as a throwback or to look like a new player in games where that is funny. Because it is free and made by Roblox, it is also a safe first pick if you are building an outfit with no Robux at all.",
  ],
  steps=[
   ("Open the official listing.", "Use the Roblox Marketplace link in the box on this page, or search the Marketplace for Pal Hair."),
   ("Check the creator and price.", "The creator should be Roblox and the price should say Free. Many copycat hairs from other creators cost Robux, so check both before you press anything."),
   ("Press Get.", "Confirm on the next screen. No Robux leaves your account while the price is 0."),
   ("Put it on.", "Open the Avatar Editor, go to Hair, and pick Pal Hair. Take off your old hair first so the two do not overlap."),
  ],
  tips=[
   "Pal Hair suits almost any look, from a plain starter outfit to a full meme avatar. Pair it with other free Roblox-made clothes if you want a classic early-2010s style for zero Robux.",
   "Save the finished look as an outfit in the Avatar Editor. That way you can swap back to it in one tap after trying other hair.",
  ],
  faq=[
   ("Is Pal Hair really free?", f"Yes. On {CHECKED_HUMAN} its Marketplace price was 0 Robux and it was on sale. Roblox can change a price at any time, so check that the item page still says Free."),
   ("Why is it called bacon hair?", "The layered strands look a little like bacon, and since the hair came on new avatars for years, \u201cbacon\u201d became slang for a new player."),
   ("What is the Pal Hair item ID?", "The item ID is 63690008. It is the number in the item's Marketplace address, not a code you redeem in a game."),
  ],
  sources=[
   ("Pal Hair (Roblox Marketplace and Roblox economy API)", "https://www.roblox.com/catalog/63690008/Pal-Hair", "name, ID, creator, price 0, on sale, release date"),
   ("Catalog:Pal Hair (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Catalog:Pal_Hair", "bacon hair nickname, default hair for new avatars, free"),
   ("Roblox Bacon Hair (games.gg)", "https://games.gg/roblox/guides/roblox-bacon-hair-meaning-how-to-get/", "free, ID 63690008, made by Roblox, release date"),
  ],
 ),
 dict(
  key="junkbot", name="Junkbot", kind="free", rid=589, itype="Bundle", type_label="Avatar bundle (body)",
  roblox_url="https://www.roblox.com/bundles/589/Junkbot", creator="Roblox", price_label="Free",
  badge="Free", status="On sale (free)",
  title="Junkbot Roblox: How to Get the Free Junkbot Bundle",
  desc="Junkbot is a free Roblox robot bundle with a full body, hat, battery and animations. See what is inside and how to claim it for 0 Robux. Get it today!",
  h1="Junkbot: How to Get the Free Robot Bundle on Roblox",
  lede="Junkbot turns your avatar into a scrappy little robot built from old toy parts. It is a full body bundle made by Roblox, and it is free.",
  extra_rows=[("Bundle ID", "589"), ("Includes", "Head, torso, arms, legs, hat, battery, 7 animations")],
  about=[
   "Junkbot is one of the most popular free bundles in the Marketplace. It replaces your whole body with a boxy robot, adds a hat and a battery on the back, and comes with a set of Rthro-style movement animations. The idea is a thrown-away toy robot that came back to life, and the patched-together look fits that story.",
   "Because it is a bundle, you are not stuck wearing all of it. You can wear only the head, keep your own body and add the battery, or mix the robot limbs with clothing. That makes it a handy free base for robot, sci-fi or meme outfits.",
  ],
  steps=[
   ("Open the bundle page.", "Use the Roblox Marketplace link on this page, or search the Marketplace for Junkbot and filter the creator to Roblox."),
   ("Make sure it says Free.", "The creator should be Roblox with the verified badge, and the price should read Free."),
   ("Press Get and confirm.", "Every part of the bundle goes into your inventory at once."),
   ("Equip the parts you want.", "In the Avatar Editor, wear the whole Junkbot outfit, or pick single parts from the head, body and accessory sections."),
  ],
  tips=[
   "Junkbot's limbs are Rthro-sized, so they are taller and chunkier than the classic blocky body. If a game looks odd with them, switch back to your usual body parts and keep just the hat or battery.",
   "Want the robot to move like a robot? Try the bundle's animations first, then swap in a different animation pack later if you prefer.",
  ],
  faq=[
   ("Is Junkbot free?", f"Yes. On {CHECKED_HUMAN} the bundle was on sale for 0 Robux, sold by Roblox."),
   ("Do I need a code to get Junkbot?", "No. There is no promo code or quest. You claim it straight from its Marketplace page. 589 is the bundle ID, not a code."),
   ("Can I wear only part of Junkbot?", "Yes. Each part shows up separately in the Avatar Editor, so you can mix pieces with your own avatar."),
  ],
  sources=[
   ("Junkbot (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/589/Junkbot", "name, ID, creator, price 0, on sale, contents"),
   ("Catalog:Junkbot (bundle) (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Catalog:Junkbot_(bundle)", "free, Rthro bundle, contents"),
   ("Junkbot price history (RoVitals)", "https://rovitals.com/marketplace/bundle/589", "price R$ 0"),
  ],
 ),
 dict(
  key="korblox-deathspeaker", name="Korblox Deathspeaker", kind="paid", rid=192, itype="Bundle", type_label="Avatar bundle (body)",
  roblox_url="https://www.roblox.com/bundles/192/Korblox-Deathspeaker", creator="Roblox", price_label="17,000 Robux",
  badge="R$ 17,000", status="On sale",
  title="Korblox Deathspeaker Roblox: Price and How to Get It",
  desc="Korblox Deathspeaker costs 17,000 Robux on Roblox. See what the bundle includes, why players want the leg, and how to buy it safely. Read the guide now!",
  h1="Korblox Deathspeaker: Price and How to Get It on Roblox",
  lede="Korblox Deathspeaker is the bundle behind the famous skinny \u201cKorblox leg.\u201d Roblox sells it for 17,000 Robux, and unlike Headless it stays on sale all year.",
  extra_rows=[("Bundle ID", "192"), ("Includes", "Torso, both arms, both legs, hood"), ("Limited?", "No (cannot be resold)")],
  about=[
   "Korblox Deathspeaker is a full skeleton-knight body from Roblox's Korblox series, first released in December 2013. Most people buy it for one piece: the right leg, which is so thin it makes your avatar look like it is standing on a bone. That one-leg look has become a status symbol, because everyone knows it costs a lot of Robux.",
   "It is not a Limited. Roblox sells as many copies as people want, so there is no resale market and no way to trade for it. The only way to own it is to buy it from Roblox. Its partner in the \u201crich avatar\u201d look, the Headless Horseman bundle, is different: it was off sale when we checked (last price 31,000 Robux) and usually only returns around Halloween.",
  ],
  steps=[
   ("Save up 17,000 Robux.", "Check your balance at the top of the Roblox site or app. Robux bought from Roblox or earned through official programs are the only safe kind."),
   ("Open the bundle page.", "Use the Roblox Marketplace link on this page. Confirm the creator is Roblox and the item is the bundle, not a look-alike leg from another creator."),
   ("Check the price, then buy.", "Make sure the price shown is the one you expect, press Buy and read the confirmation screen before you confirm."),
   ("Equip the leg (or the whole set).", "In the Avatar Editor, open the body section and pick Korblox Deathspeaker Right Leg for the classic look, or wear every piece for the full knight."),
  ],
  tips=[
   "Buy it only if you really love the look. 17,000 Robux is a lot, and Roblox purchases are generally not refundable.",
   "Ignore anyone offering a \u201cfree Korblox\u201d through a link, a game or a giveaway. The real item is only sold by Roblox, and those offers are a common way to steal accounts.",
  ],
  faq=[
   ("How much is Korblox on Roblox?", f"17,000 Robux, and it was on sale when we checked on {CHECKED_HUMAN}."),
   ("Is Korblox a Limited?", "No. It is a regular bundle, so it cannot be traded or resold, and Roblox does not run out of copies."),
   ("Can I get Korblox for free?", "No. The real bundle has to be bought from Roblox. Free \u201cKorblox\u201d items are look-alikes from other creators, not the real leg."),
  ],
  sources=[
   ("Korblox Deathspeaker (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/192/Korblox-Deathspeaker", "ID, creator, price 17,000, on sale, contents"),
   ("Korblox Deathspeaker: price, contents and how to get it (onlyfarms.gg)", "https://onlyfarms.gg/wiki/rblx/korblox-deathspeaker-meaning", "17,000 Robux, not Limited, no resale"),
   ("Headless and Korblox price today (RoRadar)", "https://roradar.info/guides/roblox-headless-korblox", "17,000 on sale; Headless off sale, last 31,000"),
   ("Catalog:Korblox Deathspeaker (bundle) (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/korblox-deathspeaker-bundle/", "price, contents, December 2013 release"),
  ],
 ),
 dict(
  key="oldschool-animation-pack", name="Oldschool Animation Pack", kind="paid", rid=667, itype="Bundle", type_label="Animation pack",
  roblox_url="https://www.roblox.com/bundles/667/Oldschool-Animation-Pack", creator="Roblox", price_label="300 Robux",
  badge="R$ 300", status="On sale",
  title="Oldschool Animation Pack Roblox: Price and How to Get It",
  desc="The Oldschool Animation Pack costs 300 Robux on Roblox. See which seven animations it changes and how to buy and equip it in a few steps. Check it out!",
  h1="Oldschool Animation Pack: Price and How to Get It on Roblox",
  lede="The Oldschool Animation Pack makes your avatar walk, run and jump like it is 2006 again. It is made by Roblox and costs 300 Robux.",
  extra_rows=[("Bundle ID", "667"), ("Includes", "Idle, walk, run, jump, fall, climb, swim")],
  about=[
   "This pack swaps your avatar's everyday movement for stiff, retro animations based on early Roblox. Your arms swing straight, your jump looks like the old classic one, and the whole thing feels like a throwback. It is one of the most favorited animation packs in the whole Marketplace.",
   "It used to be much cheaper. The pack originally sold for 80 Robux, and players noticed the jump to 300 Robux in mid-2026. If you bought it back then, you still own it and do not need to buy it again.",
  ],
  steps=[
   ("Open the pack's page.", "Use the Roblox Marketplace link on this page, or search for Oldschool Animation Pack with the creator set to Roblox."),
   ("Check the price.", "It should say 300 Robux. Make sure you have enough Robux in your balance."),
   ("Buy it.", "Press Buy and confirm. All seven animations land in your inventory together."),
   ("Equip the animations.", "Open the Avatar Editor, go to Animations, and choose the Oldschool ones for each slot you want to change."),
  ],
  tips=[
   "You can mix packs. Many players use the Oldschool walk and run with a different idle, so it is worth trying each slot separately.",
   "Some games use their own animations and ignore the ones you equip, so the pack shows up best in hangout and roleplay games.",
  ],
  faq=[
   ("How much is the Oldschool Animation Pack?", f"300 Robux when we checked on {CHECKED_HUMAN}. It was on sale from Roblox."),
   ("Why did the price go up?", "It originally cost 80 Robux and rose to 300 Robux in mid-2026, around the time other Roblox animation packs went up too."),
   ("Does it work in every game?", "No. It works in games that let players use their own avatar animations. Games with custom movement may replace it."),
  ],
  sources=[
   ("Oldschool Animation Pack (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/667/Oldschool-Animation-Pack", "ID, creator, price 300, on sale, the seven animations"),
   ("Catalog:Oldschool Animation Pack (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/oldschool-animation-pack/", "price 300, original price 80"),
   ("Oldschool Animation Pack market data (IntelBricks)", "https://www.intelbricks.com/marketplace/item/667", "price R$ 300, for sale"),
   ("Oldschool Animation Pack went from 80 to 300 Robux (r/roblox)", "https://www.reddit.com/r/roblox/comments/1us7cmk/oldschool_animation_pack_went_from_80_robux_to/", "price rise, July 2026"),
  ],
 ),
 dict(
  key="valkyrie-helm", name="Valkyrie Helm", kind="limited", rid=1365767, itype="Asset", type_label="Hat (Limited)",
  roblox_url="https://www.roblox.com/catalog/1365767/Valkyrie-Helm", creator="Roblox",
  rap=286262, value=290000, value_disputed=True, value_label="Value (Rolimons)",
  price_label="Limited: RAP 286,262", badge="RAP 286,262", status="Off sale: resale only",
  title="Valkyrie Helm Roblox: RAP, Value and How to Get It",
  desc="Valkyrie Helm is a classic Roblox Limited with a RAP of 286,262 Robux. See its value, cheapest resale price and how players get one. Read the guide now!",
  h1="Valkyrie Helm: RAP, Value and How to Get It on Roblox",
  lede="The Valkyrie Helm is a winged Norse helmet from 2008 and one of the best-known Limiteds on Roblox. You can only get one from another player now.",
  extra_rows=[("Item ID", "1365767"), ("Released", "January 26, 2008"), ("Value", "290,000 (Rolimons and BloxOP; see note)")],
  value_note="Value is an estimate from trading sites, not a Roblox price. On December 11, 2026 Rolimons and BloxOP both listed 290,000, RoUtility listed 300,000 and RoTrades listed 270,000, so we show the majority figure, 290,000, and keep it marked disputed. RAP is worked out from Roblox\'s own sales and was 286,262 on Roblox\'s resale data, Rolimons, RoUtility and BloxOP, down from 292,402 on December 10. RoTrades and RBXInvest still showed 292,402, most likely because they update at other times. The cheapest listing moves all day (about 289,442 on Roblox\'s catalog data when read), so check the item page for the live number.",
  about=[
   "The Valkyrie Helm is a blue helmet with a pair of white wings, inspired by the valkyries of Norse myth. Roblox released it in January 2008, and it has long since gone off sale. Today it is a Limited, which means every copy changes hands between players.",
   "It is popular with traders because it is easy to sell. Thousands of copies exist and dozens of sellers list it at once, so the price stays close to its RAP. Both Rolimons and RoUtility rated its demand very high on our latest check. That makes it a common \u201cstep up\u201d item for traders moving into bigger Limiteds.",
  ],
  steps=[
   ("Know the going rate.", "Look at the RAP and the cheapest listing on the item page. A fair buy is usually near the RAP, which was 286,262 Robux when we checked."),
   ("Open the official item page.", "Use the Roblox Marketplace link on this page. Confirm the creator is Roblox and the item shows the Limited tag."),
   ("Buy from the resellers list.", "Scroll below the price chart and pick the cheapest seller you are happy with. Read the confirmation screen before you confirm."),
   ("Or trade for it.", "If you own other Limiteds, you can offer them in a trade through Roblox's official Trade feature. Roblox has its own trading rules, so read its Trading on Roblox page first."),
  ],
  tips=[
   "Never pay anyone outside Roblox for a Limited, and never send items first on trust. Roblox cannot undo trades or return items lost in off-platform deals.",
   "Values move. Check the RAP and sales history on the day you buy, not a number you saw weeks ago.",
  ],
  faq=[
   ("How much is the Valkyrie Helm worth?", f"On December 11, 2026 its RAP was 286,262 Robux, and Rolimons and BloxOP valued it at 290,000 (RoUtility said 300,000 and RoTrades said 270,000). The cheapest listing is usually close to the RAP but changes all day."),
   ("Can I buy the Valkyrie Helm from Roblox?", "No. Roblox no longer sells it. You buy it from another player's resale listing or trade for it."),
   ("What does RAP mean?", "RAP is Roblox's recent average price, worked out from what players actually paid for the item in recent sales."),
  ],
  sources=[
   ("Valkyrie Helm (Roblox Marketplace and Roblox economy API)", "https://www.roblox.com/catalog/1365767/Valkyrie-Helm", "ID, creator, Limited, off sale, release date, average price 286,262"),
   ("Valkyrie Helm (Rolimons)", "https://www.rolimons.com/item/1365767", "RAP 286,262, value 290,000, demand"),
   ("Valkyrie Helm (RoUtility)", "https://routility.io/catalog/1365767", "RAP 286,262, value 300,000, cheapest listing, demand very high"),
   ("Valkyrie Helm value, RAP and price history (BloxOP)", "https://bloxop.com/items/valkyrie-helm-1365767", "RAP 286,262, value 290,000"),
   ("Valkyrie Helm (RoTrades)", "https://rotrades.com/items/1365767", "value 270,000, RAP not yet updated"),
   ("Trading on Roblox (Roblox Support)", "https://en.help.roblox.com/hc/en-us/articles/203313310-Trading-on-Roblox", "how to buy or trade for a Limited"),
   ("What RAP means (RoVitals)", "https://rovitals.com/marketplace/bundle/589", "what RAP stands for and how it differs from a site's own value"),
  ],
 ),
 dict(
  key="dominus-empyreus", name="Dominus Empyreus", kind="limited", rid=21070012, itype="Asset", type_label="Hat (Limited U)",
  roblox_url="https://www.roblox.com/catalog/21070012/Dominus-Empyreus", creator="Roblox",
  rap=13577229, value=110000000,
  price_label="Limited U: RAP 13,577,229", badge="RAP 13.6M", status="Off sale: resale only",
  title="Dominus Empyreus Roblox: RAP, Value and How to Get It",
  desc="Dominus Empyreus is one of the rarest Roblox Limiteds, valued at 110 million Robux. See its RAP, history and why almost no one can buy it. Read more now!",
  h1="Dominus Empyreus: RAP, Value and How to Get It on Roblox",
  lede="Dominus Empyreus is the original hat in the Dominus series, a white hood from 2010 that is one of the rarest and most valuable items on Roblox.",
  extra_rows=[("Item ID", "21070012"), ("Released", "January 23, 2010"), ("Original price", "13,337 Robux"), ("Value", "110,000,000 (Rolimons)")],
  value_note="The RAP of 13,577,229 matched on Roblox, Rolimons, RoTrades and RBXPortfolio on December 10, 2026. The 110,000,000 value is an estimate from Rolimons, also shown on RoTrades. It is far above RAP because the item almost never sells, so its last few sales are years apart.",
  about=[
   "Dominus Empyreus is the hat that started the Dominus series, which is how Roblox itself describes it. It is a white hood with a dark, hidden face. Roblox sold it in January 2010 for 13,337 Robux as a Limited U, so only a small, fixed number of copies were ever made. It went off sale long ago, and every copy now sits in a player's inventory.",
   "Because so few exist, the numbers look strange. The RAP is about 13.6 million Robux, but Rolimons values it at 110 million, since owners will not sell anywhere near the RAP. Both Rolimons and RoTrades rated its demand as terrible, which here means almost nobody can afford it, not that nobody wants it.",
  ],
  steps=[
   ("Accept that it is out of reach for most players.", "There is no cheap way to get it. Anyone selling a \u201cDominus\u201d for a few Robux or real money is either selling a fake or running a scam."),
   ("Check the official item page.", "Use the Roblox Marketplace link on this page. The creator is Roblox and the item has the Limited U tag."),
   ("Look at the resellers list.", "When we checked, only a couple of copies were listed, and the cheapest asked about 618 million Robux, far above the RAP."),
   ("Trade with Limiteds of similar value.", "Big Dominus deals happen through Roblox's official Trade feature between collectors. Read Roblox's Trading on Roblox page and never trade outside it."),
  ],
  tips=[
   "Want the look without the price? Search the Marketplace for hooded hats from Roblox and check the price and creator before you buy. Some look similar, but none of them is the real Dominus.",
   "Treat any \u201cfree Dominus\u201d giveaway as a scam. The real hat can only move between accounts through Roblox's own resale and trade system.",
  ],
  faq=[
   ("How much is Dominus Empyreus worth?", f"On {CHECKED_HUMAN} its RAP was 13,577,229 Robux and Rolimons valued it at 110,000,000 Robux."),
   ("How much did Dominus Empyreus cost originally?", "Roblox sold it for 13,337 Robux when it came out in January 2010."),
   ("Can you still buy Dominus Empyreus?", "Not from Roblox. A copy only changes hands when an owner sells or trades it, and that is very rare."),
  ],
  sources=[
   ("Dominus Empyreus (Roblox Marketplace and Roblox economy API)", "https://www.roblox.com/catalog/21070012/Dominus-Empyreus", "ID, creator, Limited U, off sale, release date, original price 13,337, RAP 13,577,229"),
   ("Dominus Empyreus (Rolimons)", "https://www.rolimons.com/item/21070012", "RAP, value 110,000,000, best price, demand, original price"),
   ("Dominus Empyreus (RoTrades)", "https://rotrades.com/items/21070012", "RAP, value, best price, demand"),
   ("Dominus Empyreus value (RBXPortfolio)", "https://rbxportfolio.com/items/dominus-empyreus", "RAP 13,577,229, value 110,000,000"),
   ("What RAP means (RoVitals)", "https://rovitals.com/marketplace/bundle/589", "what RAP stands for and how it differs from a site's own value"),
  ],
 ),
]

import itemsfree2 as _F2
for _it in ITEMS:
    _it["pub"] = PUBLISHED_TZ
ITEMS += [dict(x, pub=PUBLISHED_TZ_2) for x in _F2.FREE2]
import itemspopular as _P
ITEMS += [dict(x, pub=_P.PUB_TZ, checked_iso=_P.CK_ISO, checked_human=_P.CK, mod_tz=_P.MOD_TZ) for x in _P.POPULAR]
import itemspopular2 as _P2
ITEMS += [dict(x, pub=_P2.PUB_TZ, checked_iso=_P2.CK_ISO, checked_human=_P2.CK, mod_tz=_P2.MOD_TZ) for x in _P2.POPULAR2]
for _it in ITEMS:
    if _it["key"] == "valkyrie-helm":
        _it.update(checked_iso="2026-12-11", checked_human="December 11, 2026", mod_tz="2026-12-11T14:50:00-05:00")
    # Each page carries its own "checked" date: older items were read on Dec 10, the newest batch on Dec 11.
    _it.setdefault("checked_iso", CHECKED_ISO); _it.setdefault("checked_human", CHECKED_HUMAN); _it.setdefault("mod_tz", MODIFIED_TZ)
LATEST_ISO = max(i["checked_iso"] for i in ITEMS)
LATEST_HUMAN = [i["checked_human"] for i in ITEMS if i["checked_iso"] == LATEST_ISO][0]
LATEST_MOD_TZ = max(i["mod_tz"] for i in ITEMS)
# Page order inside the grids: free first, then paid, then off-sale.
_ORDER = {"free": 0, "paid": 1, "limited": 2, "offsale": 2}
ITEMS.sort(key=lambda i: _ORDER[i["kind"]])
for _it in ITEMS:
    _it["slug"] = f"roblox-item-{_it['key']}.html"
    _it["img"] = f"assets/items/roblox-item-{_it['key']}.webp"
    _it["img_alt"] = f"{_it['name']} Roblox item thumbnail"

BY_KEY = {i["key"]: i for i in ITEMS}
BY_KEY_PATH = {i["slug"]: i for i in ITEMS}

CSS = r"""
/* ===== Roblox item pages + item cards (ip-) ===== */
.ip-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;list-style:none;margin:0;padding:0}
.ip-card{position:relative;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--hl);border-radius:14px;overflow:hidden;box-shadow:var(--sh);transition:border-color .15s,transform .15s}
.ip-card:hover{border-color:var(--acc);transform:translateY(-2px)}
.ip-card .ip-img{display:block;aspect-ratio:1;background:radial-gradient(circle at 50% 40%,#1c2a38 0%,#101821 75%);border-bottom:1px solid var(--hl)}
.ip-card .ip-img img{display:block;width:100%;height:100%;object-fit:contain;padding:8%}
.ip-card .ip-b{display:flex;flex-direction:column;gap:6px;padding:12px 14px 14px;flex:1}
.ip-card .ip-t{margin:0;font-size:.74rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.ip-card h3{margin:0;font-size:1rem;line-height:1.3;font-weight:800}
.ip-card h3 a{color:#fff;text-decoration:none}
.ip-card h3 a:after{content:"";position:absolute;inset:0}
.ip-card .ip-go{margin-top:auto;font-size:.85rem;font-weight:700;color:var(--acc)}
.ip-badge{align-self:flex-start;display:inline-block;padding:3px 10px;border-radius:999px;font-size:.8rem;font-weight:800;white-space:nowrap}
.ip-free{background:rgba(74,222,128,.14);color:var(--ok);border:1px solid rgba(74,222,128,.4)}
.ip-paid{background:rgba(255,176,32,.12);color:var(--acc2);border:1px solid rgba(255,176,32,.4)}
.ip-ltd{background:rgba(167,139,250,.14);color:#c4b5fd;border:1px solid rgba(167,139,250,.45)}
.ip-groups{display:grid;gap:22px}
.ip-groups h3.ip-gh{margin:0 0 10px;font-size:.82rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.ip-checked{margin:12px 0 0;font-size:.85rem;color:var(--mut)}
/* item page */
.ip-wrap{display:grid;grid-template-columns:minmax(0,1fr);gap:22px;margin-top:28px}
.ip-box{background:var(--card);border:1px solid var(--hl);border-radius:14px;box-shadow:var(--sh);overflow:hidden;align-self:start}
.ip-box figure{margin:0;background:radial-gradient(circle at 50% 40%,#1c2a38 0%,#101821 75%);border-bottom:1px solid var(--hl);position:relative}
.ip-box figure img{display:block;width:100%;max-width:300px;height:auto;margin:0 auto;padding:16px}
.ip-box figcaption{position:absolute;right:10px;bottom:8px;font-size:.7rem;color:var(--mut)}
.ip-box dl{margin:0;padding:6px 16px 4px}
.ip-box dl div{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-top:1px solid var(--hl);font-size:.92rem}
.ip-box dl div:first-child{border-top:0}
.ip-box dt{color:var(--mut);flex:0 0 auto;max-width:45%}
.ip-box dd{margin:0;flex:1 1 auto;text-align:right;font-weight:700;color:#fff;min-width:0;overflow-wrap:anywhere}
.ip-box .ip-buy{display:block;margin:6px 16px 16px;text-align:center}
.ip-box .ip-chk{margin:0;padding:0 16px 14px;font-size:.8rem;color:var(--mut);text-align:center}
.ip-main .sx:first-child{margin-top:0}
.ip-note{background:rgba(167,139,250,.08);border:1px solid rgba(167,139,250,.35);border-radius:14px;padding:14px 16px;color:#cbd8e3;line-height:1.6;font-size:.93rem;margin:12px 0 0;max-width:70ch}
.ip-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin:0 0 4px;max-width:760px}
.ip-stats div{background:var(--card);border:1px solid var(--hl);border-radius:12px;padding:12px 14px}
.ip-stats span{display:block;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.ip-stats b{display:block;font-size:1.15rem;color:#fff;margin-top:2px}
.ip-stats .ip-dis{border-color:rgba(251,191,36,.45)}.ip-stats .ip-dis b{color:#fbbf24}.ip-stats .ip-dis em{display:block;font-style:normal;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#fbbf24;margin-top:2px}
.ip-tips{margin:0;padding-left:20px;color:#cbd8e3;line-height:1.7;max-width:70ch}
.ip-tips li{margin:0 0 8px}
.ip-free{border-color:#4ade80;color:#4ade80;background:rgba(74,222,128,.14)}
.ip-pills{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px;padding:0;list-style:none}
.ip-pills a{display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:999px;border:1px solid var(--hl2);background:var(--card);color:#e6eef5;font-weight:700;font-size:.88rem;text-decoration:none}
.ip-pills a:hover{border-color:var(--acc);color:#fff}
.ip-pills a span{font-size:.75rem;color:var(--mut);font-weight:700}
.ip-pills a.p-free{border-color:rgba(74,222,128,.55)}.ip-pills a.p-paid{border-color:rgba(255,176,32,.55)}.ip-pills a.p-ltd{border-color:rgba(167,139,250,.6)}
.ip-sec{scroll-margin-top:84px}
.ip-sec-intro{max-width:70ch;color:#cbd8e3;line-height:1.65;margin:0 0 14px}
.ip-sec-free .sx-h h2{color:#4ade80}.ip-sec-paid .sx-h h2{color:var(--acc2)}.ip-sec-ltd .sx-h h2{color:#c4b5fd}
.ip-sec-free .ip-card{border-color:rgba(74,222,128,.28)}.ip-sec-ltd .ip-card{border-color:rgba(167,139,250,.3)}
.ip-explain{background:rgba(167,139,250,.08);border:1px solid rgba(167,139,250,.35);border-radius:12px;padding:12px 14px;color:#cbd8e3;font-size:.92rem;line-height:1.55;margin:0 0 14px;max-width:70ch}
.ip-explain b{color:#e1d9ff}
@media(min-width:640px){.ip-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(min-width:960px){.ip-grid{grid-template-columns:repeat(6,minmax(0,1fr))}.ip-wrap{grid-template-columns:minmax(0,1fr) 320px}.ip-box{position:sticky;top:84px;order:2}.ip-main{order:1}}
"""


def badge_html(it):
    cls = {"free": "ip-free", "paid": "ip-paid", "limited": "ip-ltd", "offsale": "ip-ltd"}[it["kind"]]
    return f'<span class="ip-badge {cls}">{esc(it["badge"])}</span>'


def card(it, prefix=""):
    return (f'<li class="ip-card"><span class="ip-img"><img src="{prefix}{it["img"]}" width="420" height="420" alt="{esc(it["img_alt"])}" loading="lazy" decoding="async"></span>'
            f'<div class="ip-b"><p class="ip-t">{esc(it["type_label"])}</p><h3><a href="{prefix}{it["slug"]}">{esc(it["name"])}</a></h3>'
            f'{badge_html(it)}<span class="ip-go">How to get it \u2192</span></div></li>')


SECTIONS = [
    ("free", "free-items", "Free items", "ip-sec-free", "ip-free",
     "Roblox-made items that cost 0 Robux and are on sale right now. Press Get on the item page and they are yours to keep. Nothing here has a copy limit."),
    ("paid", "paid-items", "Paid items", "ip-sec-paid", "ip-paid",
     "Popular items you buy with Robux while Roblox still sells them. The price on each card is what Roblox charged when we checked."),
    ("limited", "offsale-items", "Off-sale and resale-only items", "ip-sec-ltd", "ip-ltd",
     "Items Roblox is not selling right now. Limiteds are resold between players and show RAP, the recent average price: the average Robux paid in recent sales, which is a guide and not a fixed price. Seasonal items such as Headless Horseman show Off sale until Roblox brings them back."),
]


def grid_section(sec):
    """Item guides for roblox-items.html: a pill row, then one section per kind. sec(id, heading, inner) is the landing page's helper."""
    _grp = {"free": ("free",), "paid": ("paid",), "limited": ("limited", "offsale")}
    counts = {k: sum(1 for i in ITEMS if i["kind"] in _grp[k]) for k in _grp}
    pcls = {"free": "p-free", "paid": "p-paid", "limited": "p-ltd"}
    pills = ('<ul class="ip-pills" aria-label="Jump to a section"><li><a href="#items">All <span>%d</span></a></li>' % len(ITEMS)
             + "".join(f'<li><a class="{pcls[k]}" href="#{sid}">{lbl.split(" and ")[0] if k=="limited" else lbl.replace(" items","")} <span>{counts[k]}</span></a></li>' for k, sid, lbl, *_ in SECTIONS).replace(">Off-sale <", ">Off sale <")
             + '</ul>')
    first = (f'<p class="sx-intro">Every item below has its own page with the item ID, the price, and steps to get it. '
             f'Each page shows the date its price was checked, most recently {LATEST_HUMAN}. Free and paid prices are Roblox\'s own, and Limited items show RAP. Item images: Roblox.</p>{pills}')
    out = sec("items", "Item guides", first)
    for k, sid, h, scls, bcls, intro in SECTIONS:
        its = [i for i in ITEMS if i["kind"] in _grp[k]]
        cards = "".join(card(i) for i in its)
        out += (f'<section class="sx ip-sec {scls}" id="{sid}" aria-labelledby="{sid}-h"><div class="sx-h"><h2 id="{sid}-h">{h}</h2>'
                f'<a class="sx-top" href="#items">Back to items <span aria-hidden="true">\u2191</span></a></div>'
                f'<p class="ip-sec-intro">{esc(intro)}</p><ul class="ip-grid">{cards}</ul></section>')
    return out


def _sec(i, h, inner):
    return (f'<section class="sx" id="{i}" aria-labelledby="{i}-h"><div class="sx-h"><h2 id="{i}-h">{h}</h2>'
            f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>{inner}</section>')


LIMITED_EXPLAIN = [
    "Roblox no longer sells this item, so there is no store price. Every copy belongs to a player, and owners list their copies for resale, which is why this page says resale only.",
    "RAP is short for recent average price. Roblox works it out from what buyers actually paid in recent sales. Treat it as a guide, not a price tag: the cheapest listing can sit above or below it, and a rare item that sells only now and then can have a RAP that lags behind the market.",
    "Value is a different number. Trading sites such as Rolimons estimate it from trades and offers, so two sites can disagree. Neither one is a price you will be charged.",
]


def prose_parts(it):
    """Original text only (no infobox, no sources), used for the word count."""
    parts = [it["lede"]] + it["about"] + (LIMITED_EXPLAIN if it["kind"] == "limited" else it.get("explain", [])) + [f"{a} {b}" for a, b in it["steps"]] + it["tips"] + [f"{q} {a}" for q, a in it["faq"]]
    if it.get("value_note"):
        parts.append(it["value_note"])
    return parts


def word_count(it):
    t = " ".join(prose_parts(it))
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\u2019\-,.]*", t))


def body(it, byline_html):
    rows = [("Type", it["type_label"]), ("Creator", it["creator"])]
    if it["kind"] == "limited":
        rows.append(("RAP", f"{rbx(it['rap'])} Robux"))
    else:
        rows.append(("Price" if it["kind"] != "offsale" else "Price", it["price_label"]))
    rows.append(("Status", it["status"]))
    rows += it["extra_rows"]
    dl = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in rows)
    box = (f'<aside class="ip-box" aria-label="{esc(it["name"])} details"><figure><img src="{it["img"]}" width="420" height="420" alt="{esc(it["img_alt"])}" fetchpriority="high" decoding="async">'
           f'<figcaption>Image: Roblox</figcaption></figure><dl>{dl}</dl>'
           f'<a class="btn ip-buy" href="{esc(it["roblox_url"])}" target="_blank" rel="noopener">View on the Roblox Marketplace</a>'
           f'<p class="ip-chk">Price checked {it["checked_human"]}</p></aside>')
    about = _sec("about", f"What is {esc(it['name'])}?", "".join(f'<p class="it-p">{esc(p)}</p>' for p in it["about"]))
    price_inner = ""
    CH = it["checked_human"]
    if it["kind"] == "limited":
        vlabel = it.get("value_label", "Value (Rolimons)")
        vtext = it.get("value_text") or rbx(it["value"])
        stats = [("RAP", f"{rbx(it['rap'])}", False), (vlabel, vtext, bool(it.get("value_disputed")))]
        if it.get("best"):
            stats.append(("Cheapest resale", rbx(it["best"]), False))
        price_inner = ('<div class="ip-stats">' + "".join(f'<div{" class=\"ip-dis\"" if d else ""}><span>{esc(a)}</span><b>{esc(b)}</b>{"<em>Disputed</em>" if d else ""}</div>' for a, b, d in stats) + '</div>'
                       f'<p class="ip-note"><b>Price checked {CH}.</b> {esc(it["value_note"])}</p>')
        price = _sec("price", f"{esc(it['name'])} RAP and value", price_inner)
    elif it["kind"] == "offsale":
        price = _sec("price", f"{esc(it['name'])} price",
                     f'<p class="it-p"><b>Price checked {CH}:</b> off sale. Roblox\'s last listed price was {esc(it["last_price"])} and the Buy button was gone, so there is no price to pay right now. Check the official item page for the current status before you plan around it.</p>')
    else:
        what = "free (0 Robux)" if it["kind"] == "free" else it["price_label"]
        price = _sec("price", f"{esc(it['name'])} price",
                     f'<p class="it-p"><b>Price checked {CH}:</b> {esc(what)}, sold by Roblox and on sale. Prices can change, so check the number on the official item page before you confirm anything.</p>')
    explain = (_sec("rap", "Resale and RAP in plain words", "".join(f'<p class="it-p">{esc(p)}</p>' for p in LIMITED_EXPLAIN)) if it["kind"] == "limited" else "")
    if it["kind"] == "offsale":
        explain = _sec("offsale", "Off sale in plain words", "".join(f'<p class="it-p">{esc(p)}</p>' for p in it["explain"]))
    steps = _sec("get", f"How to get {esc(it['name'])}",
                 '<ol class="it-steps">' + "".join(f"<li><b>{esc(a)}</b> {esc(b)}</li>" for a, b in it["steps"]) + "</ol>")
    tips = _sec("tips", "Tips and who it suits", '<ul class="ip-tips">' + "".join(f"<li>{esc(t)}</li>" for t in it["tips"]) + "</ul>")
    faq = (f'<section class="sx faq" id="faq" aria-labelledby="faq-h"><div class="sx-h"><h2 id="faq-h">{esc(it["name"])} FAQ</h2>'
           f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>'
           + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in it["faq"]) + "</section>")
    src = "".join(f'<li><a href="{esc(u)}" rel="nofollow noopener" target="_blank">{esc(t)}</a><span>Used for: {esc(w)}</span></li>' for t, u, w in it["sources"])
    srcs = _sec("sources", "Sources", f'<p class="sx-intro">Checked on {CH}. Each fact on this page was confirmed by at least two sources.</p><ul class="it-src">{src}</ul>')
    _g = ("limited", "offsale") if it["kind"] in ("limited", "offsale") else (it["kind"],)
    same = [i for i in ITEMS if i["kind"] in _g]
    _k = same.index(it)
    others = [same[(_k + n) % len(same)] for n in range(1, min(len(same), 6))]
    others = others[:5] if len(same) > 5 else others
    if len(others) < 4:
        others += [i for i in ITEMS if i["kind"] not in _g][: 4 - len(others)]
    more = _sec("more", "More Roblox item guides", f'<ul class="ip-grid">{"".join(card(i) for i in others)}</ul>'
                '<p class="sx-also" style="margin-top:18px">Back to <a href="roblox-items.html">all Roblox items</a> · <a href="how-to-get-free-items-roblox.html">how to get free items on Roblox</a> · <a href="roblox-promo-codes.html">Roblox promo codes</a></p>')
    kicker = {"free": "Free Roblox item", "paid": "Roblox Marketplace item", "limited": "Roblox Limited", "offsale": "Off-sale Roblox item"}[it["kind"]]
    hero = (f'<section class="hh" id="top"><div class="wrap">{{CRUMBS}}<div class="hh-in" style="max-width:760px">'
            f'<p class="hh-kicker">{esc(kicker)} · {esc("RAP " + rbx(it["rap"]) if it["kind"] == "limited" else ("Last price " + it["last_price"] if it["kind"] == "offsale" else it["price_label"]))}</p><h1>{esc(it["h1"])}</h1>'
            f'<p class="hh-lede">{esc(it["lede"])}</p><p class="hh-meta">{byline_html}</p></div></div></section>')
    main = f'<div class="wrap it"><div class="ip-wrap">{box}<div class="ip-main">{about}{price}{explain}{steps}{tips}{faq}{srcs}</div></div>{more}</div>'
    return hero + main


def ld(it, base, person, org):
    url = base + it["slug"]
    return [
        {"@context": "https://schema.org", "@type": "WebPage", "@id": url + "#webpage", "name": it["h1"], "headline": it["title"],
         "description": it["desc"], "url": url, "datePublished": it["pub"], "dateModified": it["mod_tz"], "inLanguage": "en",
         "author": person, "publisher": org, "isPartOf": {"@type": "WebSite", "name": "Roblox Guides", "url": base},
         "primaryImageOfPage": {"@type": "ImageObject", "url": base + it["img"], "width": 420, "height": 420, "creditText": "Roblox"},
         "about": {"@type": "Thing", "name": it["name"], "url": it["roblox_url"]}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in it["faq"]]},
    ]
