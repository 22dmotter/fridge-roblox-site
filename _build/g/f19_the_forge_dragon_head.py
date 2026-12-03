import forgelib as F
G = F.make(slug="the-forge-dragon-head-pickaxe", order=19, kw="get the dragon head pickaxe",
 title="How to Get the Dragon Head Pickaxe in The Forge",
 h1="How to Get the Dragon Head Pickaxe in The Forge: Full Quest Guide",
 desc="How to get the Dragon Head Pickaxe in The Forge: Raven quests that open the cave, three hearts for Auron, Mjelatkhan and Morveth, and the 2.2M price. See how!",
 kw2=["the forge dragon head pickaxe","how to get dragon head pickaxe","the forge corruption's heart","the forge golem heart","the forge yeti heart"],
 related=["the-forge-raven-cave","the-forge-heavenly-pickaxe","the-forge-prismatic-pickaxe","the-forge-combat-guide"],
 ids=["mZTDwprWZAw","4m_6hZugwCw"],
 lead="The <strong>Dragon Head Pickaxe</strong> has the highest Mine Power of the Island 3 pickaxes. It's carved from a dragon's skull and sits at the bottom of a quest chain that starts in the Raven Cave. Fridge has a Short and a full video on how to get the Dragon Head Pickaxe, both from January 3, 2026, the day the Raven Cave update launched.",
 heading="Watch Fridge's Dragon Head Pickaxe Videos",
 sections=[
 ("stats","Dragon Head Pickaxe Stats","""<div class="table-wrap"><table><caption>Dragon Head Pickaxe (Forge Wiki, November 11, 2026)</caption><thead><tr><th scope="col">Stat</th><th scope="col">Value</th></tr></thead><tbody>
<tr><td>Mine Power</td><td>750</td></tr><tr><td>Speed</td><td>+10%</td></tr><tr><td>Luck</td><td>+78%</td></tr><tr><td>Rune slots</td><td>4</td></tr><tr><td>Rarity</td><td>Mythical</td></tr><tr><td>Cost</td><td>2,200,000 Gold (1,936,000 with the Goblin race)</td></tr></tbody></table></div>"""),
 ("steps","How to Unlock the Dragon Head Pickaxe","""<ol class="steps"><li><strong>Finish two of the three Raven quests</strong> to open the cave. Our <a href="the-forge-raven-cave.html">Raven Cave guide</a> lists every objective.</li><li>Go down to <strong>Corruption's Heart</strong>, the hidden core of the island and home of the Demonic Spiders. The Forge Wiki notes that you buy the Dragon Head Pickaxe there.</li><li>Do <strong>Auron's</strong> quest: bring 1 <strong>Prismatic Heart</strong>.</li><li>Do <strong>Mjelatkhan's</strong> quest: bring 1 <strong>Yeti Heart</strong>.</li><li>Do <strong>Morveth's</strong> quest: bring 1 <strong>Golem Heart</strong>.</li><li>Buy the pickaxe for 2,200,000 Gold.</li></ol>
<p>The three quests form \"The Cult's Questline\" on the wiki and must be done in that order: Auron, then Mjelatkhan, then Morveth.</p>"""),
 ("hearts","Where to Get the Three Hearts","""<div class="table-wrap"><table><caption>Heart ores needed</caption><thead><tr><th scope="col">Heart</th><th scope="col">Rarity</th><th scope="col">Source</th></tr></thead><tbody>
<tr><td>Prismatic Heart</td><td>Legendary</td><td>Dropped by Prismarine Spiders in The Frost Nest (drop chance disputed, see below)</td></tr>
<tr><td>Yeti Heart</td><td>Mythic</td><td>Defeat the Yeti at The Peak</td></tr>
<tr><td>Golem Heart</td><td>Divine</td><td>Defeat the Golem boss through the Colossal Gate at The Peak (1 in 8 drop)</td></tr></tbody></table></div>
<p>The Golem gate only opens from XX:00 to XX:15 and from XX:30 to XX:45 each hour, so plan your runs. Boss tips are in our <a href="the-forge-combat-guide.html">combat guide</a>.</p>"""),
 ("worth","Is It Worth It?","""<p>If you're mining The Peak's crystals, it's worth the effort. It has 750 Mine Power against the Heavenly Pickaxe's 725 and the Prismatic's 650, plus +10% speed. The Heavenly has more Luck (+85% vs +78%), so pick based on whether you need raw power or rare-ore luck. Fridge's video calls it the \"Crimson Cavern Update\". On the wiki, the cave is the Raven Cave, also described as the Crimson Depths.</p>""")],
 faq=[("How do you get the Dragon Head Pickaxe in The Forge?","Complete two Raven quests to open the cave, finish the Auron, Mjelatkhan and Morveth quests with a Prismatic, Yeti and Golem Heart, then buy it for 2,200,000 Gold."),
      ("Where is the Dragon Head Pickaxe?","At Corruption's Heart, the hidden core below the Raven Cave on the Frostspire Expanse."),
      ("How much is the Dragon Head Pickaxe in The Forge?","2,200,000 Gold, or 1,936,000 with the Goblin race discount.")],
 sources=[F.wiki("Dragon_Head_Pickaxe","Dragon Head Pickaxe"),F.wiki("Auron_(Quest)","Auron quest"),F.wiki("Mjelatkhan_(Quest)","Mjelatkhan quest"),F.wiki("Morveth_(Quest)","Morveth quest"),F.wiki("Prismatic_Heart","Prismatic Heart"),F.wiki("Yeti_Heart","Yeti Heart"),F.wiki("Golem","Golem boss"),F.wiki("Frostspire_Expanse","Frostspire Expanse")],
 howto=("How to get the Dragon Head Pickaxe",[("Open the cave","Finish two of the three Raven quests.","steps"),("Bring a Prismatic Heart","Complete Auron's quest.","steps"),("Bring a Yeti Heart","Complete Mjelatkhan's quest.","steps"),("Bring a Golem Heart","Complete Morveth's quest.","steps"),("Buy the pickaxe","Pay 2,200,000 Gold.","steps")]))

# --- Dec 2026 depth pass: verified ore data from forge_data.json ---
import forgeores as O
_hearts = O.named(["Prismatic Heart", "Yeti Heart", "Golem Heart"])
G = O.add_sections(G, [
 ("heart-stats", "The Three Hearts as Ores: Stats and Traits", O.table(_hearts, f"Heart ore stats (two-source, checked {O.CHECKED})", cols=("rarity","chance","multiplier","price","trait")) + """
<p>Each heart is consumed by the Dragon Head recipe, but each one is also a strong weapon ore. Before you hand them over, it helps to know what you're giving up:</p>
<ul>
<li><strong>Prismatic Heart</strong> (4.3x, $112.50) gives the most crit chance for its tier: +20% critical chance, +5% critical damage and a 15% chance to freeze.</li>
<li><strong>Yeti Heart</strong> ($150) adds +30% critical chance, +10% critical damage and +10% attack speed. Sources split between 6x and 7.7x for its multiplier, so it shows a dash.</li>
<li><strong>Golem Heart</strong> (8.5x, $187.50) is the strongest of the three: +40% critical chance, +15% critical damage and a 25% chance to slow.</li>
</ul>
<p>Our take: if you only have one of each, the pickaxe is the better long-term use. Its 750 Mine Power speeds up every future heart and Divine ore run. If you're forging a crit weapon right now, farm a second Golem Heart first.</p>
<p>Drop chances show dashes because two groups of sources publish very different odds. The Golem Heart, for example, is listed at about 1 in 9,259 by one group and 1 in 55,555 by the other.</p>""" + '<details><summary>Source notes for these numbers</summary>' + O.note_list(_hearts) + '</details>'),
], O.SRC)
