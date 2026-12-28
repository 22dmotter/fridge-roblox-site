from macrolib import make, EXO_BSS, EXO_CTA_URL, EXO_CTA_REL, EXO_GUIDES
import macrohublib as MH

WIKI = "https://bee-swarm-simulator.fandom.com/wiki/"
DELTIA = "https://deltiasgaming.com/all-fields-in-bee-swarm-simulator-roblox/"
CALC = "https://beeswarmsimulatorcalculator.net/database/fields"
SLOTS = "https://beeswarmsimulatorcalculator.net/calculators/hive-slots"
DL = f'<a href="{EXO_CTA_URL}" rel="{EXO_CTA_REL}" target="_blank">ExoPanda downloads page</a>'

G = make(
    slug="bee-swarm-simulator-macro",
    kw="bee swarm simulator macro",
    title="Bee Swarm Simulator Macro (2026): Best Free AFK Pick",
    h1="Best Bee Swarm Simulator Macro in 2026: Free AFK Farming With ExoPanda",
    desc="The best free Bee Swarm Simulator macro for 2026: ExoPanda's AFK Apiarist, which fields to farm by bee count, hive tips and setup steps. Start farming now.",
    kw2=["bee swarm macro", "bss macro", "bee swarm simulator afk macro", "free bee swarm macro"],
    related=["best-roblox-macros", "fisch-exopanda-macro", "bee-swarm-simulator-codes", "what-is-a-roblox-macro", "grow-a-garden-macro", "fisch-macro", "tag-macro"],
    lead="A Bee Swarm Simulator macro runs the game's core loop for you. You fill your bag in a field, walk home, turn pollen into honey, and repeat. That loop is exactly what a macro is good at. Our #1 pick for Bee Swarm is ExoPanda's free Apiarist macro. Below you'll find what it does, which fields to point it at as your swarm grows, a few hive basics that make AFK sessions pay off, and a step-by-step setup.",
    sections=[
        ("top", "#1 Bee Swarm macro: ExoPanda", MH.feature_html("h3", "top-pick", compact=True, guide_btn=("See all recommended Roblox macros", "best-roblox-macros.html"), ctx="Bee Swarm Simulator macro setups")),
        ("what", "What a Bee Swarm macro actually does",
         f"""<p>Every Bee Swarm session follows the same rhythm. Your bees collect pollen in a field until your bag is full, then you carry it back to your hive and convert it into honey. Honey buys bags, tools, eggs and hive slots, so the faster that loop runs, the faster your swarm grows. A macro takes over the walking and collecting so the loop keeps running while you're away from the keyboard.</p>
<p>According to <a href="{EXO_BSS}" rel="nofollow noopener" target="_blank">ExoPanda's Bee Swarm guide</a>, its Apiarist macro:</p>
<ul>
<li><strong>Walks your chosen fields</strong> on a path each cycle and picks up tokens as it goes.</li>
<li><strong>Grabs collectibles</strong>, including crosshair pickups and warning-disk drops.</li>
<li><strong>Keeps your swarm working</strong> so bees don't sit idle between runs.</li>
<li><strong>Supports private servers</strong>, which keeps other players out of your path.</li>
</ul>
<p>ExoPanda says the Apiarist is free with no key system. It's also labeled <strong>beta</strong>, so some fields or mechanics may not be fully supported yet. Check ExoPanda's changelog before you leave it running for hours.</p>"""),
        ("fields", "Which field to macro at each stage",
         f"""<p>Fields sit behind bee gates. You can only enter a gated field once your hive holds enough bees. The gate numbers below are confirmed by the <a href="{WIKI}Fields" rel="noopener" target="_blank">Bee Swarm Simulator Wiki</a> field pages, <a href="{DELTIA}" rel="noopener" target="_blank">Deltia's Gaming</a> and the <a href="{CALC}" rel="noopener" target="_blank">BSS Calculator field database</a>. Field colors come from the wiki and the calculator site.</p>
<table>
<thead><tr><th>Stage</th><th>Bees needed</th><th>Fields</th><th>Color</th></tr></thead>
<tbody>
<tr><td>Starter</td><td>None</td><td>Sunflower, Dandelion, Mushroom, Blue Flower, Clover</td><td>Sunflower and Dandelion white, Mushroom red, Blue Flower blue</td></tr>
<tr><td>Early</td><td>5</td><td>Strawberry, Spider, Bamboo</td><td>Red, white, blue</td></tr>
<tr><td>Early to mid</td><td>10</td><td>Pineapple, Stump</td><td>White, blue</td></tr>
<tr><td>Mid</td><td>15</td><td>Cactus, Pumpkin, Pine Tree, Rose</td><td>Pine Tree blue, Rose red</td></tr>
<tr><td>Late</td><td>25</td><td>Mountain Top</td><td>Mixed red and blue</td></tr>
<tr><td>Endgame</td><td>35</td><td>Pepper Patch, Coconut</td><td>Red, white</td></tr>
</tbody>
</table>
<p><strong>Our rule of thumb (opinion, not a game rule):</strong> point the macro at the best gated field you can reach in the color you're building toward. Red-leaning swarms work toward Rose and then Pepper Patch. Blue swarms move from Bamboo to Pine Tree. White-leaning swarms tend to farm Spider and Pineapple before Coconut. When a new gate opens, retest. A bigger field can still lose to a closer one if the walk home eats into each cycle.</p>"""),
        ("hive", "Hive and bee basics before you go AFK",
         f"""<ul>
<li><strong>Bee count unlocks fields.</strong> A basic hive has 25 slots. You can buy 25 more at the Mountain Top Shop, up to 50 bees total. The first extra slot costs 3 million honey, and the price climbs steeply from there (<a href="{WIKI}Hive_Slot" rel="noopener" target="_blank">wiki</a>, <a href="{SLOTS}" rel="noopener" target="_blank">BSS Calculator</a>).</li>
<li><strong>Your bag sets the cycle length.</strong> A bigger bag means fewer trips home per hour. Upgrading your bag is usually the cheapest boost to AFK honey.</li>
<li><strong>Check bee preferences.</strong> Some bees like or dislike particular fields. For example, Spicy Bee likes Pepper Patch, while Frosty Bee and Fuzzy Bee dislike it. Each field's <a href="{WIKI}Pepper_Patch" rel="noopener" target="_blank">wiki page</a> and the <a href="https://techwiser.com/all-fields-bee-swarm-simulator/" rel="noopener" target="_blank">TechWiser field list</a> show these preferences.</li>
<li><strong>Use a private server.</strong> ExoPanda recommends one so other players don't walk through your path or throw off timing.</li>
<li><strong>Spend your codes first.</strong> Free boosts and items from <a href="bee-swarm-simulator-codes.html">our Bee Swarm Simulator codes list</a> stack well with a long session.</li>
</ul>"""),
        ("setup", "How to set up the ExoPanda Bee Swarm macro",
         f"""<ol>
<li><strong>Download ExoPanda</strong> from the official {DL}. The macOS build is Apple Notarized.</li>
<li><strong>Set display scaling to 100%</strong> on Windows. ExoPanda's guide says the macro won't start above 100%.</li>
<li><strong>Join Bee Swarm Simulator</strong>, ideally in a private server, and stand at your hive.</li>
<li><strong>Open ExoPanda</strong> and choose Bee Swarm Simulator (Apiarist) from the game list.</li>
<li><strong>Pick your fields and collectible options</strong> using the stage table above.</li>
<li><strong>Press Start or F3.</strong> Press F3 again to stop. Keep the Roblox window in focus, because inputs go to whichever window is active.</li>
</ol>
<p>Want more detail? Read <a href="{EXO_BSS}" rel="nofollow noopener" target="_blank">ExoPanda's own Apiarist guide</a> or the <a href="best-roblox-macros.html">best Roblox macros ranking</a>.</p>"""),
        ("alt", "Alternative: Natro Macro",
         """<p>Natro Macro is a long-running, Bee Swarm-only macro. Its official Discord listing describes it as "approved and endorsed by the creator of BSS". Its <a href="https://github.com/NatroTeam/NatroMacro" rel="noopener" target="_blank">GitHub README</a> says Natro has no website and that its only official downloads are that repository and its Discord. Skip any other "Natro" download site. We list ExoPanda first because one free hub also covers Fisch, Grow a Garden and other games.</p>"""),
    ],
    howto=("Set up a Bee Swarm Simulator macro with ExoPanda", [
        ("Download ExoPanda", "Get ExoPanda from its official downloads page. The macOS build is Apple Notarized.", "setup"),
        ("Set scaling to 100%", "On Windows, set display scaling to 100% so the macro can start.", "setup"),
        ("Choose your field", "Pick the best field your bee count unlocks, matched to your bee color.", "fields"),
        ("Start the Apiarist", "Select Bee Swarm Simulator (Apiarist), choose fields and collectibles, then press F3 to start or stop.", "setup"),
    ]),
    faq=[
        ("What is the best Bee Swarm Simulator macro in 2026?",
         "Our #1 pick is ExoPanda's Apiarist macro. It's free, it walks your chosen fields, collects tokens and collectibles, and supports private servers. It's still labeled beta."),
        ("Is the ExoPanda Bee Swarm macro free?",
         "Yes. ExoPanda says the Apiarist and its other macros are free to use, with no key system."),
        ("Which field should I macro in Bee Swarm Simulator?",
         "Use the best gated field your bee count unlocks that matches your swarm's color. Gates open at 5, 10, 15, 25 and 35 bees, and Pepper Patch and Coconut are the 35-bee endgame fields."),
        ("Why won't my Bee Swarm macro start?",
         "Usually it's Windows display scaling. ExoPanda needs scaling at 100%, so change that setting, reopen the app, and click into the Roblox window before you hit F3."),
        ("Does the ExoPanda macro work on Mac?",
         "ExoPanda offers a macOS build that is Apple Notarized. Its Bee Swarm setup steps are written for Windows, so check the guide for current Mac support."),
        ("Is Natro Macro still an option?",
         "Yes. Natro is a Bee Swarm-only macro. Download it only from its GitHub repository or official Discord."),
    ],
    sources=[
        ("ExoPanda downloads (official)", EXO_CTA_URL),
        ("ExoPanda Bee Swarm (Apiarist) guide", EXO_BSS),
        ("Bee Swarm Simulator Wiki: Fields", WIKI + "Fields"),
        ("Bee Swarm Simulator Wiki: Hive Slot", WIKI + "Hive_Slot"),
        ("Deltia's Gaming: All fields in Bee Swarm Simulator", DELTIA),
        ("BSS Calculator: field database", CALC),
        ("BSS Calculator: hive slot prices", SLOTS),
        ("NatroTeam/NatroMacro on GitHub", "https://github.com/NatroTeam/NatroMacro"),
        ("Fridge: Bee Swarm Simulator codes", "bee-swarm-simulator-codes.html"),
    ],
)
G["modified"] = "2026-12-04"
