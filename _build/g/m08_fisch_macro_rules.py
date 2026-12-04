from macrolib import make, EXO_FISCH, EXO_TOS, TOS, CHEAT

DOT = "https://dotesports.com/roblox/news/how-to-macro-in-fisch-setting-up-autohotkey-and-v11"
R_FAQ = "https://www.reddit.com/r/FischRoblox/comments/1gyu513/is_it_ok_to_use_a_macro/"
R_RULES = "https://www.reddit.com/r/FischRoblox/comments/1x2zyhr/fisch_new_rules_regarding_to_the_macros/"
R_DEEP = "https://www.reddit.com/r/FischRoblox/comments/1x2hnu4/macro_bannable/"
R_EXO = "https://www.reddit.com/r/FischRoblox/comments/1ui496l/is_exopanda_macro_bannable/"
R_REPORT = "https://www.reddit.com/r/FischRoblox/comments/1xe1joq/are_there_actually_people_that_was_banned_because/"
RM_EXO = "https://robloxmacros.com/fisch-macro/exopanda-fisch-macro/"
ATH = "https://allthings.how/how-to-macro-in-fisch-afk-fishing-macro-setup-guide/"
GH_FREEW = "https://github.com/freew-w/fisch-macro"

def a(u, t):
    return f'<a href="{u}" rel="noopener" target="_blank">{t}</a>'

G = make(
    slug="is-macroing-allowed-in-fisch",
    kw="is macroing allowed in fisch",
    title="Is Macroing Allowed in Fisch? Rules & Ban Risk (2026)",
    h1="Is Macroing Allowed in Fisch? What the Rules Say in 2026",
    desc="Is macroing allowed in Fisch? What Fisch's Discord rules say, why memory-reading macros get flagged, and how to check a tool before you AFK. Read the rules!",
    kw2=["are fisch macros bannable", "does fisch allow macros", "safe fisch macros", "is exopanda bannable in fisch", "fisch macro rules", "is deepfish macro bannable", "is fischmate safe"],
    related=["fisch-macro", "fisch-exopanda-macro", "is-exopanda-safe", "fisch-codes", "what-is-a-roblox-macro", "roblox-auto-clicker", "tag-macro"],
    game="Fisch",
    date="2026-12-03",
    lead=("Short answer: <strong>Fisch's own Discord rules allow macros in the game but ban sharing them</strong>, and players report that macros which read Roblox's memory are treated as exploits and can get you banned. "
          "Roblox's platform rules still apply on top of that, so \"allowed in Fisch\" never means \"zero risk for your Roblox account.\" This page sums up what the rules say, which parts we could confirm, and how to tell an input-only macro from a memory reader. "
          "For Fridge's AFK video and what auto fishing does, see the main <a href=\"fisch-macro.html\">Fisch macro guide</a>. <strong>Last checked <time datetime=\"2026-12-03\">December 3, 2026</time></strong>."),
    sections=[
        ("rules", "What Fisch's rules say about macros",
         f"""<p>Fisch's macro rule lives in the game's official Discord server, which Fridge could not open directly. Two independent sources agree on the core of it, so we treat that part as confirmed:</p>
<ul>
<li>{a(DOT, "Dot Esports")} (updated March 26, 2025) quotes the Discord's <em>Macro Sharing</em> rule: "While macros are allowed within Fisch, any form of sharing is disallowed and can result in an immediate Ban and possibly an additional Game Ban." The rule lists streaming macros in voice channels, sending macros or links to macro sites, asking for macros, and discussing how to get or show off macro tools.</li>
<li>A Fisch player on {a(R_FAQ, "r/FischRoblox")} (November 24, 2024) quoted the Discord FAQ: "Is macroing allowed? Yes but it's heavily frowned upon and bannable in some cases. Don't spread them, screenshare them, or create injectable scripts."</li>
</ul>
<p>So the confirmed part is simple: using a macro in Fisch is tolerated, <strong>sharing or advertising one in Fisch's community is not</strong>, and injectable scripts are bannable. Those quotes are from 2024 and 2025, and Fisch can change its rules at any time, so check the current rules channel in the official Discord before you rely on them.</p>"""),
        ("memory", "Input-only macros vs. memory-reading macros",
         f"""<p>Not every "Fisch macro" works the same way, and the difference matters for bans:</p>
<ul>
<li><strong>Input-only (screen-based) macros</strong> look at pixels on your screen and press keys or click for you. The archived open-source {a(GH_FREEW, "freew-w Fisch Macro")} on GitHub, for example, says in its FAQ that it does not read or modify Roblox's memory or inject code.</li>
<li><strong>Memory-reading tools</strong> read data straight out of the running Roblox process, such as where the fish or bar is, instead of watching the screen. That is a long-standing exploit technique, not just "pressing keys."</li>
<li><strong>Injected scripts and executors</strong> run code inside Roblox. Fisch's FAQ lists "injectable scripts" as bannable, and Roblox's {a(CHEAT, "Cheating and Exploiting")} page says exploiting will lead to account deletion.</li>
</ul>
<p><strong>Reported, not confirmed by Fridge:</strong> in October 2026, Fisch players on {a(R_RULES, "r/FischRoblox")} shared screenshots of an updated macro rule and said Fisch had clarified that macros which read the game's memory count as exploits and are bannable, naming specific tools. Several players in {a(R_DEEP, "a separate October 2026 thread")} repeated that memory readers are the ones getting banned. We could not see the rule text ourselves, so treat the tool names as community reports.</p>"""),
        ("exopanda", "Is ExoPanda bannable in Fisch?",
         f"""<p>This is the most searched version of the question. Here is what can and cannot be checked:</p>
<ul>
<li><strong>What ExoPanda says:</strong> its {a(EXO_TOS, "Terms of Service")} (last updated July 25, 2026) describe screen, color and AI detection with simulated mouse and keyboard input, say the core automation does not inject into Roblox, and say you are responsible for following Roblox's terms and for any bans. Its {a(EXO_FISCH, "Fisch guide")} (modified October 9, 2026) lists auto cast, perfect cast, auto shake and auto reel.</li>
<li><strong>What others report:</strong> the third-party site {a(RM_EXO, "RobloxMacros.com")} and players on {a(R_EXO, "r/FischRoblox")} say ExoPanda's Fisch macro has an optional <em>memory mode</em> that reads game data directly. ExoPanda's own Fisch guide does not mention it. If that mode exists, it is the kind of tool players say Fisch now treats as an exploit.</li>
</ul>
<p>Fridge cannot verify how ExoPanda works internally and is not affiliated with it. Our full write-up is <a href="is-exopanda-safe.html">Is ExoPanda safe?</a>, and if you decide to use it, the <a href="fisch-exopanda-macro.html">ExoPanda Fisch macro setup guide</a> covers features, settings and fixes.</p>"""),
        ("others", "What about DeepFish, Fischmate and other Fisch macros?",
         f"""<ul>
<li><strong>DeepFish:</strong> {a(ATH, "All Things How")} describes DeepFish ALPHA as an AutoHotkey script on GitHub that reacts to pixels and sends keystrokes and does not read game memory. Players in the {a(R_DEEP, "October 2026 Reddit thread")} said it is not one of the memory readers. That points to the lower-risk input-only type, but it is still automation under Roblox's rules, and no one can promise it will not get you banned.</li>
<li><strong>Fischmate:</strong> we could not find an official site, source code or a reliable write-up for a Fisch tool by this name, so we cannot say anything about how it works or whether it is safe. Treat any tool you cannot trace to a real source as untrusted.</li>
<li><strong>Old scripts like "Fisch Macro v11":</strong> {a(DOT, "Dot Esports")} walks through this AutoHotkey script and notes you download it at your own risk. Old scripts can break after Fisch updates.</li>
</ul>"""),
        ("check", "How to check a Fisch macro before you run it",
         """<ol class="steps">
<li><strong>Find out how it sees the game.</strong> Read the tool's own FAQ or README. "Screen," "pixel" or "image detection" means input-only. "Memory," "offsets," "process" or "reads game data" means a memory reader.</li>
<li><strong>Refuse anything that changes Roblox.</strong> A launcher or bootstrapper that edits Roblox files, a request to turn off antivirus, or a script you paste into Roblox are all red flags.</li>
<li><strong>Never enter your Roblox password or cookie.</strong> A macro does not need your login.</li>
<li><strong>Download only from the official source</strong> you can trace, not a Discord file or a YouTube description link.</li>
<li><strong>Do not share or ask for macros in Fisch's Discord.</strong> That alone breaks the Macro Sharing rule.</li>
<li><strong>Assume the account risk is yours.</strong> A tool that "works" for weeks is not the same as a tool that is allowed. Players on Reddit describe bans that followed reports from other players.</li>
</ol>"""),
        ("risk", "Fisch macro ban risk at a glance",
         """<div class="table-wrap"><table><caption>How each kind of Fisch automation lines up with the rules (checked December 3, 2026)</caption>
<thead><tr><th scope="col">Type</th><th scope="col">Fisch's rules</th><th scope="col">Roblox's rules</th><th scope="col">Risk</th></tr></thead>
<tbody>
<tr><td>Input-only macro or auto clicker</td><td>Allowed in-game; sharing it is bannable (confirmed)</td><td>Not an official feature; automation can still break the Terms of Use</td><td>Lower, not zero</td></tr>
<tr><td>Memory-reading "macro"</td><td>Reported as treated like an exploit (unconfirmed)</td><td>Cheating and exploiting can lead to account deletion</td><td>High</td></tr>
<tr><td>Injected script or executor</td><td>Bannable (Discord FAQ)</td><td>Exploiting; frequent malware source</td><td>Highest</td></tr>
</tbody></table></div>
<p>If you would rather not take the risk at all, fish the session yourself and use the developers' own rewards, starting with our checked <a href="fisch-codes.html">Fisch codes</a> and the <a href="roblox-fisch.html">Roblox Fisch wiki</a>. Picking gear? The <a href="fisch-best-rods.html">best Fisch rods (2026)</a> list shows which rod to get next, and the <a href="fisch-rods.html">Fisch rods list</a> has every rod's stats and passive.</p>"""),
    ],
    faq=[
        ("Is macroing allowed in Fisch?",
         "Fisch's Discord rules, as quoted by Dot Esports and Fisch players, say macros are allowed in the game but sharing them is bannable. Injectable scripts are bannable, and players report memory-reading macros are treated as exploits. Roblox's own rules still apply."),
        ("Is ExoPanda bannable in Fisch?",
         "It can be. ExoPanda says its core automation is screen-based and does not inject, but third-party sites and players say its Fisch macro has an optional memory mode, the kind of tool players say Fisch bans. ExoPanda's terms leave the ban risk with you."),
        ("Is the DeepFish macro bannable?",
         "DeepFish ALPHA is described as an input-only AutoHotkey script that does not read game memory, which is the lower-risk type. It is still automation, so no one can promise you will not be banned."),
        ("Is Fischmate safe?",
         "We could not find an official site, source code or reliable write-up for a Fisch tool called Fischmate, so Fridge cannot say it is safe. Treat any tool you cannot trace to a real source as untrusted."),
        ("Can I share my macro in the Fisch Discord?",
         "No. Fisch's Macro Sharing rule bans sharing, streaming, linking, asking for or showing off macros in the server, and breaking it can lead to a Discord ban and a game ban."),
        ("Are there safe Fisch macros?",
         "No macro is guaranteed safe. Input-only macros carry the least risk under Fisch's rules, memory readers and injected scripts carry the most, and every option is still unofficial under Roblox's Terms of Use."),
    ],
    sources=[
        ("Dot Esports: How to macro in Fisch (quotes the Discord Macro Sharing rule)", DOT),
        ("r/FischRoblox: Is it ok to use a macro? (quotes the Discord FAQ, Nov 2024)", R_FAQ),
        ("r/FischRoblox: Fisch new rules regarding to the macros (Oct 2026)", R_RULES),
        ("r/FischRoblox: Macro bannable? (Oct 2026)", R_DEEP),
        ("r/FischRoblox: Is ExoPanda macro bannable? (Jun 2026)", R_EXO),
        ("ExoPanda Fisch guide (third party, not affiliated)", EXO_FISCH),
        ("RobloxMacros.com: ExoPanda Fisch macro guide (third party)", RM_EXO),
        ("r/FischRoblox: Are there people banned because of ExoPanda? (Oct 2026)", R_REPORT),
        ("All Things How: DeepFish ALPHA setup", ATH),
        ("GitHub: freew-w Fisch Macro README (archived)", GH_FREEW),
        ("Fridge: Fisch macro guide", "fisch-macro.html"),
    ],
)
G["modified"] = "2026-12-03"
