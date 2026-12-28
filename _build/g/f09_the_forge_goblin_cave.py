import forgelib as F
G = F.make(slug="the-forge-goblin-cave", order=9, kw="unlock the goblin cave",
 title="How to Unlock the Goblin Cave in The Forge (Quest Guide)",
 h1="How to Unlock the Goblin Cave in The Forge: Every Goblin King Quest",
 desc="How to unlock the Goblin Cave in The Forge: each Goblin King quest and cost, where the cave sits, the crystal ores inside and whether it pays off. See it.",
 kw2=["the forge goblin cave","the forge goblin king quest","how to unlock goblin cave the forge","the forge crystal ores","the forge goblin village"],
 related=["the-forge-goblin-lord-quest","the-forge-galaxite","the-forge-volcanic-depths","the-forge-bard-quest"],
 ids=["DvczuG8-rXA"],
 lead="The <strong>Goblin Cave</strong> is a crystal cave on the Forgotten Kingdom, locked behind the Goblin King's questline. In my tutorial I walk through all five Goblin King requests—including farming essences to pay for the pricey fifth one—and grabbing the key off his chair. Here is every quest step, what it costs, and what is inside.",
 heading="Watch My Goblin Cave Tutorial", first_person=True,
 sections=[
 ("where","Where the Goblin King Is","""<p>From the Forgotten Kingdom spawn, don't take the path up to the Ruined Cave. Keep going <strong>down</strong> the path until you see two goblins guarding the <strong>Goblin Village</strong>. The Goblin King lives there. Pro Game Guides notes that the guards won't let <strong>Zombie</strong>-race players in, but any other race can enter.</p>"""),
 ("quests","Every Goblin King Quest","""<div class="table-wrap"><table><caption>Goblin King questline (Forge Wiki)</caption><thead><tr><th scope="col">Quest</th><th scope="col">Bring</th><th scope="col">Reward (XP)</th></tr></thead><tbody>
<tr><td>Goblin King 1</td><td>5,000 Gold</td><td>1,000</td></tr>
<tr><td>Goblin King 2</td><td>3 Topaz + 10,000 Gold</td><td>1,500</td></tr>
<tr><td>Goblin King 3</td><td>5 Diamond + 15,000 Gold</td><td>2,500</td></tr>
<tr><td>Goblin King 4</td><td>5 Emerald + 20,000 Gold</td><td>4,500</td></tr>
<tr><td>Let's get over it!</td><td>Final payment</td><td>7,500</td></tr></tbody></table></div>
<p>That's 50,000 Gold across the first four quests. Allthings.how puts the total for the whole questline at <strong>85,000 Gold</strong>, including the final step. When you finish, the Goblin King gives you the key to the Goblin Cave.</p>"""),
 ("unlock","How to Unlock the Cave","""<p>To unlock the Goblin Cave once you've saved up:</p>
<ol class="steps"><li>Mine Topaz, Diamond and Emerald in the Ruined Cave while you save Gold.</li><li>Hand in each Goblin King quest in order.</li><li>Collect the <strong>Goblin Cave key</strong> after the last payment.</li><li>Use it on the cave entrance to the right of the Goblin King.</li></ol>"""),
 ("inside","What's Inside the Goblin Cave","""<p>The Forge Wiki describes it as a dangerous cavern full of slimes and rare crystals. Its crystal ores include Blue, Crimson, Green, Magenta and Orange Crystal Ore (Epic), Rainbow Crystal (Legendary) and Arcane Crystal (Mythic). Arcane Crystal is a key crafting ingredient for Heavenite and Stolen Heart. Bring a strong pickaxe: Pro Game Guides suggests Mythril, Lightite, Magma, Arcane or Demonic.</p>
<p>When Fridge made his video in December 2025, Galaxite could also drop here at 1 in 1,000,000. It's now crafted in the Void Cave instead. See our <a href="the-forge-galaxite.html">Galaxite guide</a>.</p>"""),
 ("worth","Is the Goblin Cave Worth It?","""<p>Not early on. The Forge Wiki's quest priority list rates the Goblin King quest <strong>low priority</strong>, and Pro Game Guides says to buy better pickaxes first. Do it once you have spare Gold and want crystal ores for crafting. Island 3 has a sequel questline from the Goblin Lord. See the <a href="the-forge-goblin-lord-quest.html">Goblin Lord quest guide</a>.</p>""")],
 faq=[("How do you unlock the Goblin Cave in The Forge?","Complete the Goblin King's questline in the Forgotten Kingdom's Goblin Village, then use the key he gives you on the cave entrance."),
      ("How much does the Goblin Cave cost?","At least 50,000 Gold plus 3 Topaz, 5 Diamond and 5 Emerald across the first four quests. Allthings.how puts the full questline at 85,000 Gold."),
      ("Can Zombies enter the Goblin Village?","No. Pro Game Guides reports that the goblin guards turn away Zombie-race players.")],
 sources=[F.wiki("Goblin_King%27s_Questline","Goblin King's Questline"),F.wiki("Goblin_King_1","Goblin King 1–4 quests"),F.wiki("Forgotten_Kingdom","Forgotten Kingdom"),F.wiki("Guide","Community guide: quest priority"),("Allthings.how: Galaxite and the Goblin Cave","https://allthings.how/galaxite-in-the-forge-how-the-1-in-a-million-ore-actually-works/"),("Pro Game Guides: Forgotten Kingdom map","https://progameguides.com/roblox/the-forge-map-all-islands-locations-level-requirements/")],
 howto=("How to unlock the Goblin Cave in The Forge",[("Find the Goblin King","Follow the lower path on the Forgotten Kingdom to the Goblin Village.","where"),("Pay the quests","Bring the Gold and ores for each Goblin King quest in order.","quests"),("Get the key","Collect the Goblin Cave key after the final quest.","unlock"),("Enter the cave","Use the key on the entrance beside the Goblin King.","unlock")]))

# --- Dec 2026 depth pass: verified ore data from forge_data.json (two-source rule applied there) ---
import forgeores as O
_gc = O.at("Goblin Cave")
G = O.add_sections(G, [
 ("crystals", "Every Goblin Cave Crystal Ore, With Stats", O.table(_gc, f"Goblin Cave ores (two-source stats, checked {O.CHECKED})") + """
<p>All seven ores come from the same five crystal rocks inside the cave: Light, Earth, Violet, Crimson and Cyan Crystals. Any crystal you break can drop any of them, so you don't need to hunt for one color.</p>
<ul>
<li><strong>The five colored crystal ores are a ladder.</strong> Orange, Magenta, Green, Crimson and Blue all share the same Epic rarity and the same 1 in 255 chance. Their multipliers climb in 0.1x steps from 3x (Orange) to 3.4x (Blue). Blue Crystal Ore is the best of the five for forging, and it also sells for the most at $51.</li>
<li><strong>Rainbow Crystal is the realistic jackpot.</strong> At 1 in 5,000 it is about 20 times rarer than any single colored crystal ore. Its 5.25x multiplier beats every ore in the Forgotten Kingdom except the two Mythics, Demonite and Darkryte.</li>
<li><strong>Arcane Crystal is the long shot.</strong> Two sources agree on a 1 in 100,000 drop chance, a 7.5x multiplier and a $112.50 sell price. The official Forge Wiki lists different numbers (9x and $135), and sources split between Mythic and Epic for its rarity, so the rarity shows a dash.</li>
</ul>""" + '<details><summary>Source notes for these numbers</summary>' + O.note_list(_gc) + '</details>'),
 ("farm", "How to Farm the Goblin Cave Efficiently", """<ol class="steps">
<li><strong>Bring your best pickaxe.</strong> Crystal rocks are tougher than Forgotten Kingdom rocks. Our <a href="the-forge-pickaxe-progression.html">pickaxe progression guide</a> shows which pickaxe to own before you start.</li>
<li><strong>Break every crystal you pass.</strong> All five crystal types share one drop table, so the fastest route is the one with the most crystals, not a specific color.</li>
<li><strong>Keep Blue and Crimson Crystal Ores for forging.</strong> They have the highest multipliers of the five (3.4x and 3.3x). Sell Orange and Magenta first if your bag fills up.</li>
<li><strong>Never sell a Rainbow Crystal or Arcane Crystal by accident.</strong> Check your inventory before using a sell-all option.</li>
<li><strong>Combine the trip with quests.</strong> The <a href="the-forge-goblin-lord-quest.html">Goblin Lord questline</a> and the <a href="the-forge-galaxite.html">Galaxite guide</a> both send you through goblin territory.</li>
</ol>
<p>Selling tip from the table: in the Goblin Cave, every ore's sell price is exactly 15 times its multiplier, from $45 for 3x Orange to $112.50 for 7.5x Arcane. A higher-multiplier ore is always worth more to sell here, so there's no hidden "sell this one" trick.</p>"""),
], O.SRC)
