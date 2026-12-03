from macrolib import make, EXO, EXO_TOS, EXO_GUIDES, EXO_FISCH, EXO_DL, TOS, CHEAT

MODCLIENT = "https://devforum.roblox.com/t/an-update-on-automated-action-against-modified-clients/3640609"
FFLAGS = "https://devforum.roblox.com/t/allowlist-for-local-client-configuration-via-fast-flags/3966569"
RM_SAFE = "https://robloxmacros.com/guides/is-exopanda-safe/"
RM_EXO = "https://robloxmacros.com/fisch-macro/exopanda-fisch-macro/"
R_EXO = "https://www.reddit.com/r/FischRoblox/comments/1ui496l/is_exopanda_macro_bannable/"
R_RULES = "https://www.reddit.com/r/FischRoblox/comments/1x2zyhr/fisch_new_rules_regarding_to_the_macros/"

def a(u, t):
    return f'<a href="{u}" rel="noopener" target="_blank">{t}</a>'

G = make(
    slug="is-exopanda-safe",
    kw="is exopanda safe",
    title="Is ExoPanda Safe? Terms & Download Check (2026)",
    h1="Is ExoPanda Safe? Terms, Memory Mode and Download Check",
    desc="Is ExoPanda safe? Our top macro pick explained: what its terms say, how its signed and notarized downloads work, and what Fisch players report. Read it now!",
    kw2=["is exopanda bannable", "is exopanda bannable in fisch", "is exo panda macro safe", "exopanda macro", "exopanda virus", "is exopanda allowed in fisch"],
    related=["fisch-exopanda-macro", "is-macroing-allowed-in-fisch", "fisch-macro", "best-roblox-macros", "grow-a-garden-macro", "roblox-auto-clicker", "tag-macro"],
    game="Roblox",
    date="2026-12-03",
    lead=("<strong>Is ExoPanda safe?</strong> ExoPanda is a free third-party macro hub for Roblox and the macro tool Fridge recommends first. Whether it is \"safe\" depends on which question you mean: the file on your PC, or what Roblox and each game think of automation. "
          "Short answer: it ships from an official, documented site, ExoPanda says its Windows releases are signed with public VirusTotal reports and its macOS build is Apple-notarized, and its terms and Fisch players add some details covered below. "
          "Fridge is not affiliated with ExoPanda and cannot verify any vendor claim for you. <strong>Last checked <time datetime=\"2026-12-03\">December 3, 2026</time></strong>."),
    sections=[
        ("what", "What ExoPanda is",
         f"""<p>ExoPanda's {a(EXO, "homepage")} calls it a free universal macro hub for Roblox, with a free version, no account required and "50K+ users." It advertises AI, image and color detection, and says it runs alongside Roblox instead of inside it. Its {a(EXO_GUIDES, "guides index")} listed these game macros on December 3, 2026:</p>
<div class="table-wrap"><table><caption>ExoPanda game macros and the status ExoPanda shows (checked December 3, 2026)</caption>
<thead><tr><th scope="col">Game</th><th scope="col">ExoPanda's label</th><th scope="col">Fridge page</th></tr></thead>
<tbody>
<tr><td>Fisch</td><td>Ready</td><td><a href="fisch-macro.html">Fisch macro</a>, <a href="fisch-exopanda-macro.html">ExoPanda Fisch setup</a> and <a href="is-macroing-allowed-in-fisch.html">Fisch macro rules</a></td></tr>
<tr><td>Grow a Garden 2</td><td>Ready</td><td><a href="grow-a-garden-macro.html">Grow a Garden macro</a></td></tr>
<tr><td>Bee Swarm Simulator</td><td>Coming Soon</td><td><a href="bee-swarm-simulator-macro.html">Bee Swarm macro</a></td></tr>
<tr><td>Sailor Piece</td><td>Ready</td><td>None yet</td></tr>
<tr><td>Anime Expedition</td><td>Ready</td><td>None yet</td></tr>
<tr><td>Mini War</td><td>Beta</td><td>None yet</td></tr>
</tbody></table></div>
<p>A "Ready" label only means the seller says the profile works. It is not approval from Roblox or from the game's developers.</p>"""),
        ("terms", "What ExoPanda's own terms say",
         f"""<p>The marketing and the legal page are worth reading side by side. ExoPanda's {a(EXO_TOS, "Terms of Service")} (last updated July 25, 2026) say:</p>
<ul>
<li>You must be <strong>18 or older</strong>, or use it with a parent's or guardian's involvement and consent.</li>
<li>It uses on-screen image, color and AI detection with simulated mouse and keyboard input, and its core automation runs as a separate program that does not inject code into Roblox.</li>
<li><strong>Optional features modify Roblox:</strong> ExoPanda says the Bootstrapper extras (custom fonts, cursors and FastFlag tweaks) change Roblox client files and settings stored on your device.</li>
<li>Roblox Corporation neither endorses nor is connected to ExoPanda.</li>
<li>You must follow Roblox's terms, and ExoPanda is <strong>not responsible for account suspensions, bans or other enforcement</strong>.</li>
</ul>
<p>The homepage says the game client "stays completely untouched," while the terms describe optional features that change local Roblox files. Both can be true only if you never turn those features on. The bootstrapper is optional, and the screen-based macros do not need it.</p>"""),
        ("ban", "What Fisch and Roblox say about tools like ExoPanda",
         f"""<p>Roblox's {a(TOS, "Terms of Use")} and {a(CHEAT, "Cheating and Exploiting")} policy are the platform-wide rules for automated play, and each game can add its own. Three points are specific to ExoPanda:</p>
<ul>
<li><strong>Memory mode in Fisch (reported):</strong> the third-party site {a(RM_EXO, "RobloxMacros.com")} and players on {a(R_EXO, "r/FischRoblox")} say ExoPanda's Fisch macro offers an optional external memory mode that reads game data directly. ExoPanda's own {a(EXO_FISCH, "Fisch guide")} does not mention it. Fisch players report that the game treats memory readers as exploits ({a(R_RULES, "October 2026 thread")}). See <a href="is-macroing-allowed-in-fisch.html">is macroing allowed in Fisch?</a></li>
<li><strong>The optional bootstrapper:</strong> ExoPanda's terms say its Bootstrapper extras (custom fonts, cursors and FastFlag tweaks) change local Roblox files, and its separate bootstrapper explainer says the Roblox client is not modified. Roblox's {a(FFLAGS, "Fast Flag allowlist")} limits which local flags work at all. The screen-based macros do not need it.</li>
<li><strong>Game rules:</strong> each game can set its own rules. Fisch's Discord allows macros in the game and bans sharing them.</li>
</ul>"""),
        ("virus", "Is ExoPanda a virus? How to check the download",
         f"""<p>Fridge has not tested ExoPanda's installer, so these are ExoPanda's own statements. Its {a(EXO_DL, "downloads page")} says the Windows installer and main app have public VirusTotal scans, and it marks the macOS builds (the hub, Recorder and Auto Clicker) as Apple-notarized. Apple notarization applies to the macOS build, not the Windows one. ExoPanda also says every release is code-signed and SHA-256 verified, and the third-party site {a(RM_SAFE, "RobloxMacros.com")} says the same and adds that antivirus tools can flag macro software because it simulates input. To get the real thing:</p>
<ol class="steps">
<li>Type the address yourself and download only from ExoPanda's official {a(EXO_DL, "downloads page")}.</li>
<li>On Windows, open the VirusTotal links on that page if you want to see the scan for yourself.</li>
<li>On a Mac, use the macOS download card, which carries the Apple-notarized label.</li>
<li>ExoPanda's troubleshooting guide covers antivirus pop-ups and whitelisting its folder.</li>
</ol>"""),
        ("verdict", "Bottom line",
         """<p>ExoPanda is our #1 macro pick because it is the best sourced and best documented tool we cover: an official site, published terms, a changelog, signed releases, an Apple-notarized macOS build and guides for each game. What to know going in: its terms say Roblox enforcement is up to you, players report an optional memory mode in its Fisch macro, and its optional bootstrapper edits local Roblox files. For setup, start with the <a href="fisch-exopanda-macro.html">ExoPanda Fisch macro guide</a>. Prefer to skip macros? Official codes live in our <a href="tag-codes.html">Roblox codes hub</a>.</p>"""),
    ],
    faq=[
        ("Is ExoPanda safe?",
         "It comes from an official, documented source, which makes it safer-sourced than random downloads. ExoPanda says its Windows releases are signed with public VirusTotal reports and its macOS build is Apple-notarized, and its terms say optional bootstrapper features modify local Roblox files. Download only from exopanda.com."),
        ("Is ExoPanda bannable?",
         "ExoPanda's terms say Roblox enforcement is the user's responsibility. Players also report an optional memory mode in its Fisch macro, which Fisch players say the game treats as an exploit; ExoPanda's own guides do not mention it."),
        ("Is ExoPanda allowed in Fisch?",
         "Fisch's Discord rules allow macros in-game but ban sharing them. Players report that memory-reading macros are treated as exploits, and third-party sites say ExoPanda's Fisch macro has an optional memory mode. Fisch has not approved ExoPanda by name in anything we could find."),
        ("Is ExoPanda free?",
         "ExoPanda's homepage advertises a free version with no account required. Check its official downloads page for current pricing before you install anything."),
        ("Is ExoPanda affiliated with Roblox?",
         "No. ExoPanda's terms say it is an independent product not affiliated with, endorsed by or sponsored by Roblox Corporation. Fridge is not affiliated with ExoPanda either."),
    ],
    sources=[
        ("ExoPanda homepage (third party, not affiliated)", EXO),
        ("ExoPanda guides index", EXO_GUIDES),
        ("ExoPanda Fisch guide", EXO_FISCH),
        ("ExoPanda downloads page", EXO_DL),
        ("Roblox DevForum: Allowlist for local client configuration via Fast Flags", FFLAGS),
        ("RobloxMacros.com: Is ExoPanda safe? (third party)", RM_SAFE),
        ("RobloxMacros.com: ExoPanda Fisch macro guide (third party)", RM_EXO),
        ("r/FischRoblox: Is ExoPanda macro bannable? (Jun 2026)", R_EXO),
        ("r/FischRoblox: Fisch new rules regarding to the macros (Oct 2026)", R_RULES),
    ],
)
G["modified"] = "2026-12-03"
