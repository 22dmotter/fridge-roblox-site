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
    title="Is ExoPanda Safe? Ban Risk & Download Check (2026)",
    h1="Is ExoPanda Safe? Ban Risk, Memory Mode and Download Safety",
    desc="Is ExoPanda safe? What its terms say, the memory mode players flag in Fisch, the bootstrapper that edits Roblox files, and safe download habits. Check it first!",
    kw2=["is exopanda bannable", "is exopanda bannable in fisch", "is exo panda macro safe", "exopanda macro", "exopanda virus", "is exopanda allowed in fisch"],
    related=["fisch-exopanda-macro", "is-macroing-allowed-in-fisch", "fisch-macro", "best-roblox-macros", "grow-a-garden-macro", "roblox-auto-clicker", "tag-macro"],
    game="Roblox",
    date="2026-12-03",
    lead=("<strong>ExoPanda</strong> is a free third-party macro hub for Roblox. Whether it is \"safe\" depends on which risk you mean: the file on your PC, or your Roblox account. "
          "Short answer: ExoPanda's own terms say it is not affiliated with Roblox and that any ban is your responsibility, players report an optional memory mode in its Fisch macro, and an optional bootstrapper edits Roblox's local files. "
          "Fridge is not affiliated with ExoPanda and cannot verify any vendor safety claim. <strong>Last checked <time datetime=\"2026-12-03\">December 3, 2026</time></strong>."),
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
<p>The homepage says the game client "stays completely untouched," while the terms describe optional features that change local Roblox files. Both can be true only if you never turn those features on. That is the honest frame: the seller does not carry the ban risk. You do.</p>"""),
        ("ban", "Is ExoPanda bannable?",
         f"""<p>It can be, like any macro. Roblox has no exception for "external" or "no injection" tools: its {a(TOS, "Terms of Use")} and {a(CHEAT, "Cheating and Exploiting")} policy apply to automated play, and Roblox says exploiting will lead to account deletion. Three ExoPanda-specific points raise the stakes:</p>
<ul>
<li><strong>Memory mode in Fisch (reported):</strong> the third-party site {a(RM_EXO, "RobloxMacros.com")} and players on {a(R_EXO, "r/FischRoblox")} say ExoPanda's Fisch macro offers an optional external memory mode that reads game data directly. ExoPanda's own {a(EXO_FISCH, "Fisch guide")} does not mention it. Fisch players report that the game treats memory readers as exploits ({a(R_RULES, "October 2026 thread")}). See <a href="is-macroing-allowed-in-fisch.html">is macroing allowed in Fisch?</a></li>
<li><strong>The optional bootstrapper:</strong> in May 2025 Roblox said it may take action, up to account termination, against {a(MODCLIENT, "modified clients")}, including the official app changed by outside tools at runtime. Roblox's {a(FFLAGS, "Fast Flag allowlist")} also limits which local flags work at all. A launcher that edits Roblox files is a different risk from a screen-only macro.</li>
<li><strong>Game rules:</strong> each game can set its own rules. Fisch's Discord bans sharing macros, and other games can kick or ban automated farming.</li>
</ul>"""),
        ("virus", "Is ExoPanda a virus?",
         f"""<p>Fridge has not tested ExoPanda's installer and cannot tell you it is clean. ExoPanda says every release is code-signed and SHA-256 verified, and the third-party site {a(RM_SAFE, "RobloxMacros.com")} says the same and adds that antivirus tools can flag any macro software because it simulates input. Those are vendor-side claims. What is certain is that fake "ExoPanda" downloads and look-alike sites are an easy way to spread malware, so:</p>
<ol class="steps">
<li>Type the address yourself and download only from ExoPanda's official {a(EXO_DL, "downloads page")}.</li>
<li>Scan the file before you run it.</li>
<li>Never enter your Roblox password, cookie or email code into any macro.</li>
<li>Close any installer that asks you to turn off antivirus.</li>
</ol>"""),
        ("verdict", "Bottom line",
         """<p>ExoPanda's own terms put the ban risk on you, some of its features go beyond watching the screen, and Fridge cannot verify any "safe" or "undetectable" claim. If you use any macro, use the screen-only mode at most, leave the bootstrapper's Roblox-file features off, and do it on an account you can afford to lose. Lower-risk progress still comes from playing the game and redeeming official codes in our <a href="tag-codes.html">Roblox codes hub</a>.</p>"""),
    ],
    faq=[
        ("Is ExoPanda safe?",
         "Fridge cannot verify it. ExoPanda says its releases are signed and its core automation does not inject into Roblox, but its terms say it is not responsible for bans and that optional bootstrapper features modify local Roblox files. Download only from its official site."),
        ("Is ExoPanda bannable?",
         "It can be. Roblox has no exception for external macros, and ExoPanda's terms leave enforcement risk with you. Players also report an optional memory mode in its Fisch macro, a kind of tool Fisch players say gets banned."),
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
        ("Roblox DevForum: An Update on Automated Action Against Modified Clients", MODCLIENT),
        ("Roblox DevForum: Allowlist for local client configuration via Fast Flags", FFLAGS),
        ("RobloxMacros.com: Is ExoPanda safe? (third party)", RM_SAFE),
        ("RobloxMacros.com: ExoPanda Fisch macro guide (third party)", RM_EXO),
        ("r/FischRoblox: Is ExoPanda macro bannable? (Jun 2026)", R_EXO),
        ("r/FischRoblox: Fisch new rules regarding to the macros (Oct 2026)", R_RULES),
    ],
)
G["modified"] = "2026-12-03"
