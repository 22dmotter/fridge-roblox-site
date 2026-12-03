import forgelib as F
G = F.make(slug="the-forge-afk-farming", order=7, kw="afk in the forge",
 title="How to AFK in The Forge (No Macro) and Farm Ores",
 h1="How to AFK in The Forge and Farm Ores Without a Macro",
 desc="How to AFK in The Forge without macros: what AFK farming can do, Roblox's 20-minute idle kick, Island 3 Divine ore spots and safe setup tips. Farm smarter!",
 kw2=["the forge afk farm","the forge afk spot","the forge divine ores","the forge afk island 3","the forge no macro"],
 related=["the-forge-money-guide","the-forge-island-3-guide","how-to-afk-in-roblox","the-forge-runes-guide"],
 ids=["DNsOSapwP7E","UjNICTvPy2c","ySem2HZbYTs"],
 lead="Want to farm while you're away from the keyboard? Fridge has three videos on how to <strong>AFK in The Forge</strong>: a quick Short, a full no-macro method for ores and essences, and a newer Island 3 spot for Divine ores. Here's what you need to know before you try it.",
 heading="Watch Fridge's AFK Farming Videos",
 sections=[
 ("how","How AFK Farming Works in The Forge","""<p>The Forge doesn't have an official auto-mine button. Fridge's method, shown in the videos, uses a spot where the game keeps giving you ore and essences while you stand still, so you don't need a macro or auto-clicker. Watch the exact position in the video: AFK spots depend on map layouts that change with updates, and we only list facts we could check.</p>
<div class="callout warn"><strong>Avoid macros and auto-clickers:</strong> third-party automation can break Roblox's rules and get accounts flagged. Fridge's videos specifically say no macro is needed. Never download \"AFK scripts\" from random sites.</div>"""),
 ("idle","Roblox's 20-Minute Idle Kick","""<p>Roblox disconnects players who have been idle for about 20 minutes. Any AFK method has to deal with that, or you'll wake up in the main menu. Our <a href="how-to-afk-in-roblox.html">how to AFK in Roblox guide</a> covers the safe options.</p>"""),
 ("divine","Island 3: Farming Divine Ores","""<p>Fridge's January 6, 2026 video is about farming <strong>Divine ores</strong> on Island 3, the Frostspire Expanse. The Forge Wiki lists these Divine ores there:</p>
<ul><li><strong>Heavenite</strong>: found only in Floating Crystals at The Peak, with a 1 in 26,666 chance and a 13.7x multiplier. It adds an Angel Smite trait to weapons.</li><li><strong>Golem Heart</strong>: dropped by the Golem boss at The Peak, with a 1 in 8 drop chance from the boss and an 8.5x multiplier.</li><li><strong>Gargantuan</strong> and <strong>Stolen Heart</strong>: crafted Divine ores. Stolen Heart is made from 1 Arcane Crystal and 3 Golem Heart.</li></ul>
<p>You'll need at least a Void Pickaxe for The Peak's crystals, according to Pro Game Guides.</p>"""),
 ("setup","Get More Out of Each AFK Session","""<ul><li><strong>Rune your pickaxe.</strong> Miner Shard runes can add Luck (5–16%) and Yield (5–15% chance of an extra ore). See our <a href="the-forge-runes-guide.html">runes guide</a>.</li><li><strong>Use Double Storage</strong> (249 Robux) if your stash fills up overnight. It's optional.</li><li><strong>Start at the top of the hour.</strong> A new world event rolls every hour, and Fortune or Ultra Fortune boosts mining.</li><li><strong>Private servers</strong> (added December 13, 2025) keep other players from crowding your spot.</li></ul>
<p>When you're back, turn the haul into Gold with our <a href="the-forge-money-guide.html">money guide</a>.</p>""")],
 faq=[("Can you AFK farm in The Forge?","Yes. Fridge shows spots where you can farm ore and essences without a macro, but Roblox still kicks idle players after about 20 minutes."),
      ("Is using a macro in The Forge allowed?","Third-party macros and auto-clickers can break Roblox's rules. Fridge's methods don't use them."),
      ("Where do you farm Divine ores in The Forge?","At The Peak on the Frostspire Expanse. Heavenite comes from Floating Crystals and Golem Heart from the Golem boss.")],
 sources=[F.wiki("Heavenite"),F.wiki("Golem_Heart","Golem Heart"),F.wiki("World_Events","World Events"),F.wiki("Runes"),F.wiki("Gamepass","Gamepasses"),("Pro Game Guides: Frostspire Expanse locations","https://progameguides.com/roblox/the-forge-map-all-islands-locations-level-requirements/")])

# --- Dec 2026 depth pass: verified ore data from forge_data.json ---
import forgeores as O
_div = [i for i in O.ITEMS if i.get("rarity") == "Divine"]
G = O.add_sections(G, [
 ("divine-table", "Every Divine Ore and Where It Comes From", O.table(_div, f"Divine ores (two-source, checked {O.CHECKED})", cols=("chance","multiplier","price","obtained_from")) + """
<p>Only two Divine ores come from rocks you can stand next to and mine on a loop. Heavenite drops from Floating Crystals, and Gargantuan drops from Large Ice Crystals and Floating Crystals. The other three come from elsewhere: Golem Heart from the Golem boss, Kyubite from Asura's Incarnate, and Stolen Heart from Large Red Crystals in the <a href="the-forge-raven-cave.html">Raven Cave</a>. That's why Fridge's AFK route focuses on The Peak's crystals.</p>
<p>Most Divine drop chances show a dash because sources publish two different sets of odds. The exception is Kyubite, where sources agree on 1 in 100. Plan for very long sessions and remember the 20-minute idle kick above.</p>""" + '<details><summary>Source notes for these numbers</summary>' + O.note_list(_div) + '</details>'),
], O.SRC)
