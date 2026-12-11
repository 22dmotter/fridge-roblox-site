"""Second batch of free Roblox item pages (data only; rendered by itempageslib.py).

Every item was read from Roblox's catalog/economy data on December 10, 2026 (free = 0 Robux, on sale, creator Roblox)
and matched against at least one independent source. Copy is our own wording."""
CK = "December 10, 2026"


def _bundle(n, slug):
    return f"https://www.roblox.com/bundles/{n}/{slug}"


FREE2 = [
 dict(
  key="woman", name="Woman", kind="free", rid=239, itype="Bundle", type_label="Avatar bundle (body)",
  roblox_url=_bundle(239, "Woman"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Woman Bundle Roblox: How to Get the Free Woman Avatar",
  desc="The Woman bundle is a free Roblox body with hair and a face, and one of the most favorited items on the site. See what it includes and get it today!",
  h1="Woman Bundle: How to Get the Free Woman Avatar on Roblox",
  lede="Woman is a free starter body made by Roblox. It comes with a full set of limbs, a face and a chestnut hair bun, and it is the most favorited free item Roblox sells.",
  extra_rows=[("Bundle ID", "239"), ("Includes", "Torso, arms, legs, face, hair bun")],
  about=[
   "Woman is a complete avatar base in one bundle. Roblox packs in a torso, both arms, both legs, a face head with a mood animation, and a hairstyle called Chestnut Bun. Put it all on and your avatar changes from the default look into a finished character without a single Robux spent.",
   "It is also the single most favorited free item Roblox makes, which says a lot about how many players start here. Because it is built from separate parts, you can treat it as a toolbox instead of a costume: keep the body and swap the hair, or wear only the face and keep your own limbs.",
  ],
  steps=[
   ("Open the bundle page.", "Use the Marketplace button in the box on this page, or search the Roblox Marketplace for Woman and set the creator to Roblox."),
   ("Confirm it is free.", "The button should say Get and the price should read Free. If you see a number of Robux, you are on a different item."),
   ("Press Get.", "The bundle and every piece inside it are added to your inventory straight away."),
   ("Wear what you like.", "Go to the Avatar Editor, then Head & Body, and choose the Woman pieces. You can pick the whole set or one part at a time."),
  ],
  tips=[
   "Free clothes behave differently on different bodies, so try on a shirt or jacket before you save the outfit. Roblox's own free clothes are a good place to start.",
   "Save the finished look as an outfit. Then you can jump back to it after testing other bodies.",
  ],
  faq=[
   ("Is the Woman bundle free?", f"Yes. On {CK} it cost 0 Robux and was on sale, sold by Roblox."),
   ("Can I use only part of the Woman bundle?", "Yes. Each piece shows up separately in the Avatar Editor, so you can mix the face, hair or limbs with other items."),
   ("What is the Woman bundle ID?", "The bundle ID is 239. It is the number in the Marketplace address, not a code you redeem."),
  ],
  sources=[
   ("Woman (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/239/Woman", "name, ID, creator, price 0, on sale, contents"),
   ("Catalog:Woman (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/woman/", "free, contents, most favorited item"),
   ("Woman, bundle 239 (rblxdb)", "https://rblxdb.com/bundles/woman-239", "0 Robux, bundle contents"),
   ("Free Roblox items finder (Domhaul)", "https://www.domhaul.com/roblox-free-items-finder", "Woman leads the most favorited free items"),
  ],
 ),
 dict(
  key="man", name="Man", kind="free", rid=238, itype="Bundle", type_label="Avatar bundle (body)",
  roblox_url=_bundle(238, "Man"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Man Bundle Roblox: How to Get the Free Man Avatar",
  desc="The Man bundle is a free Roblox body with brown hair and a face. See what is inside, how to claim it for 0 Robux and how to wear it. Get it now!",
  h1="Man Bundle: How to Get the Free Man Avatar on Roblox",
  lede="Man is the free body that pairs with Woman. Roblox gives you the limbs, a face and a brown haircut in one bundle, all for 0 Robux.",
  extra_rows=[("Bundle ID", "238"), ("Includes", "Torso, arms, legs, face, brown hair")],
  about=[
   "Man is one of the free base bodies from Roblox. The bundle holds a torso, both arms and legs, a face head with its mood animation, and a short brown hairstyle, so it works as a ready-made character the moment you equip it.",
   "Plenty of players use it as a clean canvas. Its parts are separate pieces, which means you can wear just the face, just the haircut, or the whole thing. It is a sensible first stop if you want a different build from the default avatar and have no Robux to spend.",
  ],
  steps=[
   ("Find the bundle.", "Tap the Marketplace link in the box on this page, or search the Marketplace for Man and filter the creator to Roblox."),
   ("Check the price.", "It should say Free. Check the creator name too, because other creators upload look-alikes."),
   ("Press Get.", "Everything in the bundle lands in your inventory at once."),
   ("Equip it.", "Open the Avatar Editor, go to Head & Body, and choose the Man pieces you want. Remove your old hair first if you only want the face or body."),
  ],
  tips=[
   "If your clothes look odd after switching bodies, try a different shirt or pants. Some items sit differently on each body shape.",
   "Want a quick style change? Keep Man's body but add one of Roblox's other free hairstyles from our item guides.",
  ],
  faq=[
   ("Is the Man bundle free?", f"Yes. When we checked on {CK}, it cost 0 Robux and Roblox had it on sale."),
   ("What comes in the Man bundle?", "A torso, both arms and legs, a face head with a mood animation, and brown hair."),
   ("Is 238 a code?", "No. 238 is the bundle ID from the Marketplace address. You get the bundle by pressing Get on its page."),
  ],
  sources=[
   ("Man (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/238/Man", "name, ID, creator, price 0, on sale, contents"),
   ("Catalog:Man (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/man/", "free, contents, body bundle"),
   ("Man, item code 238 (RobloxID)", "https://robloxid.com/character/man-238/", "ID 238, free, creator Roblox"),
   ("Man: how to get (Roblox Den)", "https://robloxden.com/promo-codes/free-items/types/bodies/man", "claim steps with the Get button"),
  ],
 ),
 dict(
  key="john", name="John", kind="free", rid=126, itype="Bundle", type_label="Avatar bundle (outfit)",
  roblox_url=_bundle(126, "John"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="John Roblox Bundle: How to Get the Free John Avatar",
  desc="John is a free Roblox bundle with a shirt, pants, hair, scarf and a full body. See what it includes and how to claim it for 0 Robux. Grab yours today!",
  h1="John Bundle: How to Get the Free John Avatar on Roblox",
  lede="John is a complete outfit made by Roblox: a full body, a shirt, pants, hair and a scarf. It costs nothing and covers every slot at once.",
  extra_rows=[("Bundle ID", "126"), ("Includes", "Body, head, shirt, pants, hair, scarf")],
  about=[
   "Unlike the plain body bundles, John arrives dressed. Besides the limbs and head, you get a shirt, a pair of pants, a haircut and a scarf, so one press of Get gives you a whole look. Roblox describes it as one of several free avatars you can swap out whenever you like.",
   "That makes it a fast pick for new accounts and for anyone who just wants a finished avatar today. Since every piece is listed on its own, you can also pull out the scarf or the hair and use them with another outfit.",
  ],
  steps=[
   ("Open John's page.", "Use the Marketplace link in the box here, or search for John with the creator set to Roblox."),
   ("Look for the Free price.", "The page should show Roblox as the creator and a Get button with no Robux cost."),
   ("Get the bundle.", "Press Get. The body, clothes and accessories are all added to your inventory."),
   ("Put it on.", "Open the Avatar Editor. Choose the whole outfit, or open the clothing, hair and accessory tabs to wear only some of the pieces."),
  ],
  tips=[
   "The scarf is the easiest piece to reuse. It looks good over plain free shirts, so it can lift a very basic outfit.",
   "If your avatar looks cluttered, remove the old hair or hat first. Two hairstyles at once will overlap.",
  ],
  faq=[
   ("Is John free on Roblox?", f"Yes. On {CK} the bundle cost 0 Robux, and Roblox had it on sale."),
   ("What does the John bundle include?", "A body, the Skeptic head, a shirt, pants, hair and a scarf, plus a mood animation."),
   ("Do I need a promo code for John?", "No. There is no code or quest. Open the page, press Get, and equip it."),
  ],
  sources=[
   ("John (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/126/John", "name, ID, creator, price 0, on sale, contents"),
   ("Catalog:John (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/john/", "free, contents, description"),
   ("John: free Roblox bundle (ElRobloxiano)", "https://exodials.com/en/gratis/john-paquete-gratis-ropa-cabello-bufanda-roblox", "free, no code needed, how to claim"),
   ("John (RoVitals)", "https://rovitals.com/marketplace/bundle/126", "price R$ 0"),
  ],
 ),
 dict(
  key="roblox-boy", name="ROBLOX Boy", kind="free", rid=109, itype="Bundle", type_label="Avatar bundle (body)",
  roblox_url=_bundle(109, "ROBLOX-Boy"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="ROBLOX Boy Bundle: How to Get the Free Roblox Boy Body",
  desc="The ROBLOX Boy bundle is a free five-part body from Roblox. See what is included, how it differs from Robloxian 2.0 and how to claim it. Get yours now!",
  h1="ROBLOX Boy Bundle: How to Get the Free Body on Roblox",
  lede="ROBLOX Boy is a free set of body parts made by Roblox. It is the package given to new male accounts, and anyone can still claim it for 0 Robux.",
  extra_rows=[("Bundle ID", "109"), ("Includes", "Torso, two arms, two legs")],
  about=[
   "ROBLOX Boy is a simple bundle with five parts: a torso, two arms and two legs. There is no hair and no head in it, so it only changes the shape of your body and leaves the rest of your outfit alone. Roblox's own description calls it a free package awarded to new users on sign-up.",
   "Do not mix it up with Robloxian 2.0, a different bundle that costs 175 Robux. The free one is bundle 109. If you only want a different build and plan to keep your current face and clothes, this is a tidy, no-cost way to do it.",
  ],
  steps=[
   ("Open bundle 109.", "Use the Marketplace link in the box on this page. Check that the name is ROBLOX Boy and the creator is Roblox."),
   ("Make sure it says Free.", "If a Robux price appears, you are looking at a different bundle such as Robloxian 2.0."),
   ("Press Get.", "All five body parts are added to your inventory."),
   ("Equip the parts.", "In the Avatar Editor, open Head & Body and select the ROBLOX Boy parts. Your hair, face and clothes stay as they were."),
  ],
  tips=[
   "Since the bundle has no head, pair it with a free face and hair from our other item guides to build a full free outfit.",
   "Check your clothes after switching. Shirts and pants can look slightly different on a new body shape.",
  ],
  faq=[
   ("Is ROBLOX Boy free?", f"Yes. The bundle cost 0 Robux and was on sale when we checked on {CK}."),
   ("Is ROBLOX Boy the same as Robloxian 2.0?", "No. Robloxian 2.0 is a separate bundle (ID 311) that sold for 175 Robux in the catalog. ROBLOX Boy is the free one."),
   ("Does the bundle include a head?", "No. It has a torso, two arms and two legs only."),
  ],
  sources=[
   ("ROBLOX Boy (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/109/ROBLOX-Boy", "name, ID, creator, price 0, on sale, contents, description"),
   ("Catalog:ROBLOX Boy (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/roblox-boy/", "free, five parts, new male users"),
   ("ROBLOX Boy (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Catalog:ROBLOX_Boy", "free, awarded to new users"),
   ("Free ROBLOX Boy (ElRobloxiano)", "https://exodials.com/en/gratis/roblox-boy-paquete-gratis-cinco-partes", "0 Robux, Robloxian 2.0 is a separate paid bundle"),
  ],
 ),
 dict(
  key="oakley", name="Oakley", kind="free", rid=125, itype="Bundle", type_label="Avatar bundle (outfit)",
  roblox_url=_bundle(125, "Oakley"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Oakley Roblox Bundle: How to Get the Free Oakley Avatar",
  desc="Oakley is a free Roblox bundle with a shirt, pants, hair, glasses and a full body. See its contents and how to claim it for 0 Robux. Get it today!",
  h1="Oakley Bundle: How to Get the Free Oakley Avatar on Roblox",
  lede="Oakley is a ready-to-wear free avatar from Roblox with a full body, a shirt, pants, hair and a pair of glasses.",
  extra_rows=[("Bundle ID", "125"), ("Includes", "Body, head, shirt, pants, hair, glasses")],
  about=[
   "Oakley is a free outfit bundle. Alongside the body parts and the Skeptic head, it adds a shirt, pants, a hairstyle and glasses. It started out as an Xbox One bundle, and from November 2021 Roblox put it on sale for free on every platform.",
   "The glasses are the standout piece, because they work with almost any face and hair. If the full outfit is not your style, take only the accessory and build around it.",
  ],
  steps=[
   ("Open the bundle.", "Use the Marketplace link in the box on this page, or search for Oakley and set the creator to Roblox."),
   ("Check for Free.", "The price must read Free. Roblox should be shown as the seller."),
   ("Press Get.", "You receive all of the shirt, pants, hair, glasses and body parts together."),
   ("Equip your favorites.", "In the Avatar Editor, select the whole outfit, or open the accessories tab to wear just the glasses."),
  ],
  tips=[
   "Glasses sit on the face, so they can clash with some facial accessories. If something looks off, take the other piece off.",
   "Oakley and John come from the same family of free outfits, so try mixing a piece or two from each.",
  ],
  faq=[
   ("Is Oakley free on Roblox?", f"Yes. Its price was 0 Robux and it was on sale when we checked on {CK}."),
   ("What is inside the Oakley bundle?", "A full body with the Skeptic head, plus a shirt, pants, hair and glasses."),
   ("Was Oakley always free?", "No. It began as an Xbox One bundle and became free for everyone in November 2021, according to two Roblox wikis."),
  ],
  sources=[
   ("Oakley (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/125/Oakley", "name, ID, creator, price 0, on sale, contents"),
   ("Catalog:Oakley (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/oakley/", "free, contents, free on all platforms since November 2021"),
   ("Oakley (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Catalog:Oakley", "free, contents, Xbox One origin"),
   ("Oakley: free outfit, hair and glasses (ElRobloxiano)", "https://exodials.com/en/gratis/oakley-paquete-gratis-cabello-gafas-roblox", "free, no code needed"),
  ],
 ),
 dict(
  key="knights-of-redcliff-paladin", name="Knights of Redcliff: Paladin", kind="free", rid=338, itype="Bundle", type_label="Avatar bundle (armor)",
  roblox_url=_bundle(338, "Knights-of-Redcliff-Paladin"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Knights of Redcliff Paladin Roblox: Free Bundle Guide",
  desc="Knights of Redcliff: Paladin is a free Roblox armor bundle with a helmet, body and Rthro animations. See what you get and how to claim it. Get it today!",
  h1="Knights of Redcliff: Paladin: How to Get the Free Armor Bundle",
  lede="The Paladin is a free knight outfit from Roblox's Redcliff series. You get armored body parts, a helmet and a set of Rthro animations without paying anything.",
  extra_rows=[("Bundle ID", "338"), ("Includes", "Armor body, head, helmet, 7 Rthro animations"), ("Released", "October 2018")],
  about=[
   "The Paladin is part of the Knights of Redcliff set, which Roblox released in October 2018. The bundle story is about the Redcliff knights standing against the Korblox, and the armor matches it: a heavy torso, arms and legs, a head, and a helmet to finish the look.",
   "It is also an Rthro bundle, so the body uses Rthro proportions instead of the classic blocky shape, and it brings the seven Rthro movement animations with it. If you want a knight or medieval avatar for free, this is a solid pick.",
  ],
  steps=[
   ("Open the Paladin page.", "Use the Marketplace link in the box here, or search for Knights of Redcliff and choose the Paladin."),
   ("Make sure it is free.", "The bundle price should read Free and Roblox should be the creator. Other Redcliff bundles may cost Robux."),
   ("Press Get.", "Every piece, including the animations, goes into your inventory."),
   ("Equip it.", "Open the Avatar Editor, then Head & Body to pick the armor, and Animations if you want the Rthro movement."),
  ],
  tips=[
   "Rthro bodies have different proportions from the classic blocky body, so a few games may scale the avatar oddly. Switch back to your usual body if a game feels awkward.",
   "The armor already covers most of the body, so extra shirts and pants rarely show. Spend your effort on the hair and accessories instead.",
  ],
  faq=[
   ("Is the Paladin bundle free?", f"Yes. On {CK} it cost 0 Robux and was on sale from Roblox."),
   ("Is it an Rthro bundle?", "Yes. It includes the Rthro body and seven Rthro animations: idle, walk, run, jump, fall, climb and swim."),
   ("When did it come out?", "Roblox released it in October 2018 as part of the Knights of Redcliff series."),
  ],
  sources=[
   ("Knights of Redcliff: Paladin (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/338/Knights-of-Redcliff-Paladin", "name, ID, creator, price 0, on sale, contents"),
   ("Catalog:Knights of Redcliff: Paladin (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/knights-of-redcliff-paladin/", "free, Rthro bundle, Redcliff series, October 2018"),
   ("Knights of Redcliff: Paladin (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Catalog:Knights_of_Redcliff:_Paladin_(2018)", "free, Rthro, released October 2018"),
   ("Knights of Redcliff: Paladin (RoVitals)", "https://rovitals.com/marketplace/bundle/338", "price R$ 0, checked December 10, 2026"),
  ],
 ),
 dict(
  key="rthro-animation-package", name="Rthro Animation Package", kind="free", rid=356, itype="Bundle", type_label="Animation pack",
  roblox_url=_bundle(356, "Rthro-Animation-Package"), creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Rthro Animation Package Roblox: How to Get It Free",
  desc="The Rthro Animation Package is a free Roblox pack with walk, run, jump and four more animations. See how to claim it for 0 Robux and equip it. Get it now!",
  h1="Rthro Animation Package: How to Get It Free on Roblox",
  lede="This is Roblox's free set of Rthro movement animations. It changes how your avatar walks, runs, jumps and swims, and it costs 0 Robux.",
  extra_rows=[("Bundle ID", "356"), ("Includes", "Idle, walk, run, jump, fall, climb, swim"), ("Released", "October 23, 2018")],
  about=[
   "Animation packs change the way your avatar moves, and this one is the free option. It has seven animations (idle, walk, run, jump, fall, climb and swim) designed for Rthro bodies. Roblox's description sums it up: made for a shiny new Rthro avatar.",
   "Most paid packs cost hundreds of Robux, so a free one is a nice way to try a different movement style. It is not tradable, but you do not need to trade it, because it is free for everyone and you can claim it once and keep it.",
  ],
  steps=[
   ("Open the pack's page.", "Use the Marketplace link in the box on this page, or search the Marketplace for Rthro Animation Package."),
   ("Check the price.", "It should say Free, with Roblox as the creator."),
   ("Press Get.", "All seven animations are added to your inventory."),
   ("Equip the animations.", "Go to the Avatar Editor, open Animations, and choose the Rthro option for each movement slot you want to change."),
  ],
  tips=[
   "The pack fits Rthro bodies best. On a classic blocky body, the movement can look stretched or odd, so test it before you save.",
   "You can mix packs by slot. Keep the Rthro walk and run, and swap in a different idle if you like.",
  ],
  faq=[
   ("Is the Rthro Animation Package free?", f"Yes. It cost 0 Robux and was on sale when we checked on {CK}."),
   ("What animations does it include?", "Idle, walk, run, jump, fall, climb and swim."),
   ("Will it work in every game?", "No. Games that use their own animations may override it, so it shows up best in games that let players use their own avatar movement."),
  ],
  sources=[
   ("Rthro Animation Package (Roblox Marketplace and Roblox catalog API)", "https://www.roblox.com/bundles/356/Rthro-Animation-Package", "name, ID, creator, price 0, on sale, seven animations, created October 23, 2018"),
   ("Catalog:Rthro Animation Package (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/rthro-animation-package/", "free, released October 23, 2018"),
   ("Rthro Animation Package (Roblox Wiki on Fandom)", "https://roblox.fandom.com/wiki/Catalog:Rthro_Animation_Package", "free animation package"),
   ("Rthro Animation Package (RobloxID)", "https://robloxid.com/animation/rthro-animation-package-356/", "ID 356, free, creator Roblox"),
  ],
 ),
 dict(
  key="belle-of-belfast-long-red-hair", name="Belle Of Belfast Long Red Hair", kind="free", rid=2956239660, itype="Asset", type_label="Hair accessory",
  roblox_url="https://www.roblox.com/catalog/2956239660/Belle-Of-Belfast-Long-Red-Hair", creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Belle of Belfast Hair Roblox: How to Get It for Free",
  desc="Belle Of Belfast Long Red Hair is a free Roblox hairstyle from Roblox itself. See its item ID, how to claim it for 0 Robux and how to wear it. Get it now!",
  h1="Belle Of Belfast Long Red Hair: How to Get It Free on Roblox",
  lede="Belle Of Belfast Long Red Hair is a long, bright red hairstyle made by Roblox. It costs 0 Robux and is one of the most popular free hairs in the Marketplace.",
  extra_rows=[("Item ID", "2956239660"), ("Released", "March 13, 2019")],
  about=[
   "This long red hairstyle came out in March 2019 and has stayed free ever since. Roblox's own description is short and to the point: rock your red locks. It is a hair accessory, so it sits on your avatar's head and replaces whichever hairstyle you were wearing before.",
   "It is one of the most favorited free hairs, which makes it a safe bet when you want an unusual color without paying. Red works well with dark outfits, and the length suits fantasy, anime and everyday looks alike.",
  ],
  steps=[
   ("Open the item page.", "Use the Marketplace link in the box on this page, or search for Belle Of Belfast and choose the version made by Roblox."),
   ("Check the label.", "It should read Free. Other creators sell similar red hair for Robux, so confirm Roblox is the seller."),
   ("Press Get.", "The hair goes straight into your inventory."),
   ("Wear it.", "Open the Avatar Editor, go to the hair section and choose it. Take off your old hair first, or the two will overlap."),
  ],
  tips=[
   "Long hair can hide small accessories on the back of the head, such as shoulder items. Check the preview from the side and back before you save.",
   "A simple black or white outfit makes the red stand out the most.",
  ],
  faq=[
   ("Is Belle Of Belfast Long Red Hair free?", f"Yes. It cost 0 Robux and was on sale when we checked on {CK}."),
   ("What is the item ID?", "The ID is 2956239660. It is the number in the Marketplace link, not a code to redeem."),
   ("Is it a limited item?", "No. It is not Limited, so there is no stock count and you do not need to rush."),
  ],
  sources=[
   ("Belle Of Belfast Long Red Hair (Roblox Marketplace and Roblox economy API)", "https://www.roblox.com/catalog/2956239660/Belle-Of-Belfast-Long-Red-Hair", "name, ID, creator, price 0, on sale, release date, description"),
   ("Catalog:Belle Of Belfast Long Red Hair (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/belle-of-belfast-long-red-hair/", "free, hair accessory, March 2019"),
   ("Belle Of Belfast Long Red Hair (RoRadar)", "https://roradar.info/ugc/2956239660", "free, released March 13, 2019"),
   ("Free Roblox hair IDs (rblxdb)", "https://rblxdb.com/catalog/hair/free", "listed as free hair with this ID"),
  ],
 ),
 dict(
  key="stadium", name="Stadium", kind="free", rid=3360686498, itype="Asset", type_label="Emote",
  roblox_url="https://www.roblox.com/catalog/3360686498/Stadium", creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="Stadium Emote Roblox: How to Get the Free Stadium Emote",
  desc="Stadium is a free Roblox cheering emote from Roblox. See its item ID, how to claim it for 0 Robux and how to use it with /e stadium. Get it today!",
  h1="Stadium Emote: How to Get It Free on Roblox",
  lede="Stadium is a free cheering emote made by Roblox. Claim it once, then play it in any game that allows emotes, using the emote wheel or a chat command.",
  extra_rows=[("Item ID", "3360686498"), ("Chat command", "/e stadium"), ("Released", "June 24, 2019")],
  about=[
   "Stadium is a short celebration emote: your avatar cheers like a fan caught up in a match. Roblox released it in June 2019, and it has stayed free ever since. Its description is simply a long, crowd-style \u201cwooo.\u201d",
   "Emotes are different from animation packs. An animation pack changes how you walk and run all the time, while an emote is something you choose to play, like a wave or a dance. Stadium is a good one to start with, because it fits wins, goals and any other happy moment.",
  ],
  steps=[
   ("Open the emote page.", "Use the Marketplace link in the box on this page, or search the Marketplace for Stadium and pick the one made by Roblox."),
   ("Confirm it is free.", "The page should show Free and Roblox as the creator."),
   ("Press Get.", "The emote is added to your inventory."),
   ("Equip it.", "Open the Avatar Editor, go to Animations, then Emotes, and drop Stadium into one of the slots on the emote wheel. You can keep up to eight emotes there."),
   ("Play it in a game.", "Open the emote menu in a game and tap Stadium, or type /e stadium in chat."),
  ],
  tips=[
   "Emotes need an R15 avatar to show up on the wheel. If yours is R6, switch the body type to R15 in the Avatar Editor first.",
   "Not every game allows emotes, and a few turn off the chat command. If nothing plays, try another game before assuming something is wrong.",
  ],
  faq=[
   ("Is the Stadium emote free?", f"Yes. It cost 0 Robux and was on sale when we checked on {CK}."),
   ("How do I use the Stadium emote?", "Equip it in the Avatar Editor's Emotes tab, then pick it from the emote wheel in a game, or type /e stadium in chat."),
   ("How many emotes can I equip?", "You can equip up to eight emotes on the wheel at once, and swap them whenever you like."),
  ],
  sources=[
   ("Stadium (Roblox Marketplace and Roblox economy API)", "https://www.roblox.com/catalog/3360686498/Stadium", "name, ID, creator, price 0, on sale, release date, description"),
   ("Catalog:Stadium (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/stadium/", "free emote, /e stadium"),
   ("Stadium: Roblox emote (RoUtility)", "https://routility.io/all-items/3360686498", "free, on sale, released June 24, 2019"),
   ("How to equip emotes (Roblox Den)", "https://robloxden.com/guides/how-to-equip-emotes-in-roblox", "Avatar, Animations, Emotes, R15"),
   ("Stadium: free emote on Roblox (Minana Tech)", "https://minanatech.com/en/stadium-emote/", "cheering emote, free"),
   ("How to emote in Roblox (RobloxDatabase)", "https://robloxdatabase.com/guides/how-to-emote-in-roblox/", "R15 needed for the emote wheel"),
   ("Expanding Emotes (Roblox newsroom)", "https://about.roblox.com/newsroom/2019/08/expanding-emotes-more-animations-more-fun", "eight emote slots, /e chat command"),
  ],
 ),
 dict(
  key="roblox-jacket", name="ROBLOX Jacket", kind="free", rid=607785314, itype="Asset", type_label="Classic shirt",
  roblox_url="https://www.roblox.com/catalog/607785314/ROBLOX-Jacket", creator="Roblox", price_label="Free", badge="Free", status="On sale (free)",
  title="ROBLOX Jacket Roblox: How to Get the Free Jacket",
  desc="The ROBLOX Jacket is a free classic shirt made by Roblox. See its item ID, how to claim it for 0 Robux and how to wear it with other free pieces. Get it!",
  h1="ROBLOX Jacket: How to Get the Free Classic Shirt on Roblox",
  lede="The ROBLOX Jacket is a free classic shirt from Roblox. It gives your avatar a jacket look without spending any Robux.",
  extra_rows=[("Item ID", "607785314"), ("Released", "January 10, 2017")],
  about=[
   "This is a classic shirt, which means it is a flat picture that wraps around your avatar's torso and arms instead of being a separate 3D piece. Roblox released it in January 2017 and describes it as the latest ROBLOX jacket. It has been free for years.",
   "Because it is plain clothing, it works well as the base layer of a free outfit. Wear it with free pants, a free hairstyle and one of the free body bundles in our item guides, and you have a full look that cost nothing.",
  ],
  steps=[
   ("Open the item page.", "Use the Marketplace link in the box on this page, or search the Marketplace for ROBLOX Jacket."),
   ("Check the seller and price.", "The creator should be Roblox and the price should say Free."),
   ("Press Get.", "The shirt is added to your inventory."),
   ("Put it on.", "In the Avatar Editor, open Clothing and then Shirts, and pick ROBLOX Jacket. It replaces the shirt you were wearing."),
  ],
  tips=[
   "A classic shirt only paints the torso and arms. Pair it with pants that match, because the shirt will not cover your legs.",
   "If another shirt is already on, the jacket replaces it. Save your old outfit first if you want to switch back.",
  ],
  faq=[
   ("Is the ROBLOX Jacket free?", f"Yes. When we checked on {CK}, it cost 0 Robux and was on sale."),
   ("Is the ROBLOX Jacket a limited item?", "No. It is regular classic clothing with no stock limit."),
   ("What is the item ID?", "The ID is 607785314. That is the number in the Marketplace link, not a code to redeem."),
  ],
  sources=[
   ("ROBLOX Jacket (Roblox Marketplace and Roblox economy API)", "https://www.roblox.com/catalog/607785314/ROBLOX-Jacket", "name, ID, creator, price 0, on sale, release date, description"),
   ("Catalog:ROBLOX Jacket (robloxs.wiki)", "https://robloxs.wiki/wiki/catalog/roblox-jacket/", "free classic shirt, 2017"),
   ("ROBLOX Jacket (RobloxID)", "https://robloxid.com/classic-shirt/roblox-jacket-607785314/", "ID, free, creator Roblox"),
   ("ROBLOX Jacket (Bloxed)", "https://bloxed.gg/items/roblox-jacket-607785314", "price 0 R$, for sale"),
  ],
 ),
]
