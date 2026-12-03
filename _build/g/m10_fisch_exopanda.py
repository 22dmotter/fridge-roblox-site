from macrolib import make, exo_cta, EXO_CTA_URL, EXO, EXO_TOS, EXO_FISCH, EXO_DL, TOS, CHEAT

XG = "https://exopanda.com/guides/"
SETUP = XG + "fisch/setup"
TROUBLE = XG + "fisch/troubleshooting"
RODS = XG + "fisch/custom-rods"
AQUA = XG + "fisch/auto-aquarium"
TOTEM = XG + "fisch/auto-totems"
APPR = XG + "fisch/auto-appraisal"
INSTALL = XG + "how-to-install-exopanda"
SYSTEM = XG + "how-to-use-the-macro-system"
COMMON = XG + "troubleshooting-common-issues"
OFFSET = XG + "err-offset-fix"
NODETECT = XG + "fix-exopanda-game-not-detected"
NOSTART = XG + "fix-macro-not-starting"
BOOT = XG + "exopanda-bootstrapper"
HOW = XG + "how-exopanda-works"
DOT = "https://dotesports.com/roblox/news/how-to-macro-in-fisch-setting-up-autohotkey-and-v11"
R_EXO = "https://www.reddit.com/r/FischRoblox/comments/1ui496l/is_exopanda_macro_bannable/"
R_RULES = "https://www.reddit.com/r/FischRoblox/comments/1x2zyhr/fisch_new_rules_regarding_to_the_macros/"
R_DEEP = "https://www.reddit.com/r/FischRoblox/comments/1x2hnu4/macro_bannable/"
R_PSA = "https://www.reddit.com/r/FischRoblox/comments/1wmyju7/fisch_macro_psa_openmacro_xternal_swift_are_more/"
RM_EXO = "https://robloxmacros.com/fisch-macro/exopanda-fisch-macro/"
ATH = "https://allthings.how/how-to-macro-in-fisch-afk-fishing-macro-setup-guide/"
GH_FREEW = "https://github.com/freew-w/fisch-macro"
GH_FEMPOOF = "https://github.com/FemPoof/fisch-macro/tree/main/"
MODCLIENT = "https://devforum.roblox.com/t/an-update-on-automated-action-against-modified-clients/3640609"

def a(u, t, ext=True):
    rel = "nofollow noopener" if "exopanda.com" in u else "noopener"
    return f'<a href="{u}" rel="{rel}" target="_blank">{t}</a>' if ext else f'<a href="{u}">{t}</a>'

G = make(
    slug="fisch-exopanda-macro",
    kw="exopanda fisch macro",
    title="ExoPanda Fisch Macro (2026): Setup, Features & Settings",
    h1="ExoPanda Fisch Macro: Setup, Features and Settings (2026)",
    desc="ExoPanda Fisch macro guide: what it automates, how to download it from the official site, the settings ExoPanda documents, fixes and the ban risk. Get started!",
    kw2=["exopanda fisch macro setup", "exopanda fisch", "fisch macro download", "best fisch macro", "exopanda auto shake auto reel", "fisch macro settings", "fisch macro not working"],
    related=["fisch-macro", "is-exopanda-safe", "is-macroing-allowed-in-fisch", "fisch-codes", "best-roblox-macros", "tag-macro"],
    game="Fisch",
    date="2026-12-03",
    videos=[("oY9ruH_KAlI", "Best AFK Fisch Macro | Make TONS of Money While AFK (Roblox Fisch)", "2026-11-16T10:25:13-08:00")],
    cover="assets/thumbs/fisch-macro.webp",
    image_alt="Thumbnail from Fridge's video Best AFK Fisch Macro | Make TONS of Money While AFK (Roblox Fisch)",
    lead=("The <strong>ExoPanda Fisch macro</strong> is the free third-party tool we feature for people who want to automate fishing in Fisch: it casts, clicks the shake prompt, plays the reel minigame and can also run an aquarium, totem and appraisal routine. "
          "This page is a hands-on guide to what it does, how to download it from the official site only, the settings ExoPanda documents and the fixes for its most common problems. "
          "We recommend it for convenience and documentation, <strong>not for safety</strong>: it is still unofficial automation, it can get an account banned, and players report an optional memory mode that Fisch treats differently. "
          "Read the warnings first. <strong>Last checked <time datetime=\"2026-12-03\">December 3, 2026</time></strong>."),
    howto=("How to set up the ExoPanda Fisch macro", [
        ("Check your PC and Roblox", "Use Windows 10 or 11 (or macOS 11+), set Windows scaling to 100%, set the display to 1920x1080 if you can, and use the Roblox app from roblox.com, not the Microsoft Store version.", "download"),
        ("Download from the official site", "Open exopanda.com/downloads by typing it yourself, download the installer, and scan it before you run it.", "download"),
        ("Run the installer", "Run the installer, click Install, then Finish to open the ExoPanda hub for the first time.", "install"),
        ("Open Fisch from the hub", "Click the Fisch tile on the hub's Home tab, or join Fisch yourself and click Launch.", "install"),
        ("Choose your options", "Leave Normal Rods selected unless you use a supported custom rod, then switch on only the extras you want.", "settings"),
        ("Start and stop with your key", "Stand near water, press the start key from the hub's Settings tab, and press it again to stop.", "start"),
    ]),
    sections=[
        ("why", "Why we feature ExoPanda for Fisch",
         f"""<p>Plenty of Fisch macro pages exist, so here is the honest case for putting ExoPanda first, based on what is documented and not on a promise:</p>
<ul>
<li><strong>It covers the whole fishing loop.</strong> ExoPanda's {a(EXO_FISCH, "Fisch guide")} lists auto cast, perfect cast, auto shake and auto reel, plus auto aquarium, auto totems and auto appraisal, all from one dashboard.</li>
<li><strong>It is documented.</strong> ExoPanda publishes a setup guide, a troubleshooting guide and a page for each feature, all modified October 9, 2026. Most older Fisch scripts are a file and a forum thread.</li>
<li><strong>It advertises a free version, no account and Windows and macOS builds.</strong> Its {a(EXO_DL, "downloads page")} says the download is free, signed on Windows and notarized by Apple on Mac, and its guides say the installer has public VirusTotal reports.</li>
<li><strong>It is current.</strong> Its terms were updated July 25, 2026 and its guides October 9, 2026, and its Fisch guide covers custom rods.</li>
<li><strong>It has a support channel.</strong> Its guides point to a Discord ticket system and an in-app bug reporter.</li>
</ul>
<p><strong>What that does not mean:</strong> those are the vendor's claims, and Fridge has not audited ExoPanda's installer or seen its source code. ExoPanda's own {a(EXO_TOS, "terms")} say it is not responsible for bans. The next two sections explain the risk, and our separate <a href="is-exopanda-safe.html">is ExoPanda safe?</a> page goes further."""),
        ("video", "Watch: Fridge's AFK Fisch macro video",
         """<p>Fridge's video above, <a href="https://www.youtube.com/watch?v=oY9ruH_KAlI" rel="noopener" target="_blank">Best AFK Fisch Macro | Make TONS of Money While AFK (Roblox Fisch)</a>, shows an AFK Fisch macro. Its description does not name the tool, but on screen the video shows ExoPanda's downloads page and desktop app, and the screenshots on this page are frames from it. It shows what AFK fishing with ExoPanda looks like. The settings below come from ExoPanda's own guides, not from the video. More about the video is on the <a href="fisch-macro.html">Fisch macro guide</a>.</p>"""),
        ("risk", "Ban risk: read this before you download",
         f"""<p><strong>What is confirmed.</strong> Fisch's Discord rules, quoted by {a(DOT, "Dot Esports")} and by a player on {a("https://www.reddit.com/r/FischRoblox/comments/1gyu513/is_it_ok_to_use_a_macro/", "r/FischRoblox")}, say macros are allowed in the game but <strong>sharing them is bannable</strong>, and injectable scripts are bannable. So do not post this page or the ExoPanda link in Fisch's Discord. Roblox's own {a(TOS, "Terms of Use")} and {a(CHEAT, "Cheating and Exploiting")} policy still apply to any automation, and no vendor can promise you will not be banned.</p>
<p><strong>Reported, not confirmed by Fridge.</strong> In October 2026, Fisch players on {a(R_RULES, "r/FischRoblox")} said Fisch clarified that macros which read Roblox's memory count as exploits and are bannable, and some players name ExoPanda among them ({a(R_DEEP, "thread")}, {a(R_EXO, "thread")}). We could not see the rule text ourselves, and ExoPanda's own documentation describes screen-based detection only. Treat this as a community report that matters if you are deciding how to run it.</p>
<p><strong>The bootstrapper edits Roblox files.</strong> ExoPanda's {a(EXO_TOS, "Terms of Service")} say its optional Bootstrapper features (custom fonts, cursors and FastFlag settings) "modify local Roblox client files and configuration" on your device. ExoPanda's separate bootstrapper explainer says the Roblox client itself is untouched. The two pages describe it differently, so leave the bootstrapper's file-editing features off unless you accept that risk. In May 2025 Roblox said it may act against {a(MODCLIENT, "modified clients")}, up to account termination.</p>
<p>If you keep going, use an account you can afford to lose. See the full <a href="is-macroing-allowed-in-fisch.html">Fisch macro rules page</a> for the source-by-source breakdown."""+"</p>"),
        ("features", "ExoPanda's Fisch macro features",
         f"""<p>Everything here comes from ExoPanda's own {a(EXO_FISCH, "Fisch guide")} and its feature pages. We have not run each feature ourselves.</p>
<div class="table-wrap"><table><caption>ExoPanda Fisch macro features as documented by ExoPanda (checked December 3, 2026)</caption>
<thead><tr><th scope="col">Feature</th><th scope="col">What ExoPanda says it does</th></tr></thead>
<tbody>
<tr><td>Auto cast and perfect cast</td><td>Equips your rod and casts. Perfect cast is listed with the core minigame features.</td></tr>
<tr><td>Auto shake</td><td>Watches for the shake prompt and clicks it as it moves around the screen. See {a(SETUP, "setup")}.</td></tr>
<tr><td>Auto reel</td><td>Handles the reel minigame by reading bar positions off the screen. Needs correct resolution and scaling (below).</td></tr>
<tr><td>Normal and custom rods</td><td>Normal Rods is the default. Custom Rods adds a dropdown of rods with their own minigames. {a(RODS, "ExoPanda says")} roughly two are supported, and the live list is inside the dropdown.</td></tr>
<tr><td>Auto aquarium</td><td>Feeds your aquarium and re-buys fish food on the hourly cooldown, with an optional auto-claim for hourly rewards. {a(AQUA, "Details")}.</td></tr>
<tr><td>Auto totems</td><td>Rotates Sundial and Aurora totems on the day and night cycle. {a(TOTEM, "Details")}.</td></tr>
<tr><td>Auto appraisal</td><td>Rerolls a fish's weight and mutation at the appraiser NPC until it hits your targets. {a(APPR, "Details")}.</td></tr>
<tr><td>Hub extras</td><td>Private server link, Auto Reconnect, Discord webhook settings, theme and global hotkeys live in the main hub. {a(SYSTEM, "Macro system guide")}.</td></tr>
</tbody></table></div>"""),
        ("modes", "Pixel mode and memory mode: what sources say",
         f"""<p>This is the part most "best Fisch macro" pages skip. What is known depends on who you ask:</p>
<ul>
<li><strong>ExoPanda's documentation:</strong> it says detection is screen-based, using AI, image and color detection, and that the core automation does not inject into Roblox ({a(HOW, "How ExoPanda works")}). Its docs also mention "version-matched offsets," calibration data tied to the current Roblox build, which it uses for detection. Fridge cannot verify how that works internally.</li>
<li><strong>Third parties:</strong> {a(RM_EXO, "RobloxMacros.com")} says the ExoPanda Fisch macro also has an optional external memory mode that reads game data directly, and that this carries a small ban risk, mostly if someone reports you. A player on {a(R_EXO, "r/FischRoblox")} describes "an AI vision mode and a memory mode."</li>
<li><strong>Other players:</strong> several Fisch players say memory-reading macros are bannable exploits and list ExoPanda among them ({a(R_DEEP, "thread")}); others report using it for months without a ban ({a(R_EXO, "thread")}). Both are anecdotes.</li>
</ul>
<p><strong>What we can say:</strong> if you use ExoPanda at all, the screen-based mode is the lower-risk choice by every source above, and the memory mode is the one players say Fisch bans. ExoPanda's own guides do not show where a mode is selected or which values to use, so this page does not give a toggle name or a recommendation for one.</p>"""),
        ("download", "Step 1: Download ExoPanda from the official site only",
         f"""{exo_cta()}
<ol class="steps">
<li><strong>Type the address yourself:</strong> <code>exopanda.com</code>. ExoPanda says that is the only official place to download it, and warns against mirrors, clones and YouTube comment links ({a(INSTALL, "install guide")}).</li>
<li><strong>Open the downloads page</strong> (<code>exopanda.com/downloads</code>) and use the Windows or macOS button. The page lists Windows 10 or 11 with 1 GB of RAM, or macOS 11 Big Sur or later, and 100 MB of free disk space.</li>
<li><strong>Check the scan reports.</strong> ExoPanda says the installer and main app are digitally signed and have public VirusTotal reports linked from that page. The reports load with JavaScript, so we could not check them. Open them yourself.</li>
<li><strong>Scan the file with your own antivirus</strong> before you run it. ExoPanda notes that macro tools are often flagged by heuristic scanners because they simulate input, so a warning does not prove malware and a clean scan does not prove safety.</li>
<li><strong>Never enter your Roblox password, cookie or email code</strong> anywhere in ExoPanda. A macro does not need your login.</li>
</ol>"""),
        ("install", "Step 2: Install and open the hub",
         f"""<ol class="steps">
<li><strong>Run the installer.</strong> ExoPanda says it is small and downloads the latest app on first run. Click <strong>Install</strong>, then <strong>Finish</strong>. Finish launches the hub and creates a desktop shortcut ({a(INSTALL, "install guide")}). Its downloads page describes the same step more loosely as "run the executable."</li>
<li><strong>Use the normal Roblox app.</strong> ExoPanda says the Microsoft Store version of Roblox is sandboxed in a way that breaks it. Install Roblox from roblox.com/download instead ({a(COMMON, "troubleshooting guide")}).</li>
<li><strong>Keep Roblox on the live version.</strong> ExoPanda says its macros only work on the current live Roblox build. The optional bootstrapper pins that build, but it is the feature that edits Roblox files (see the ban-risk section). The manual alternative is to update Roblox yourself ({a(OFFSET, "ERR-OFFSET fix")}).</li>
<li><strong>Open the Fisch tile.</strong> On the hub's Home tab, the Fisch tile launches Roblox and joins public Fisch for you, or you can join manually and click <strong>Launch</strong> ({a(SETUP, "Fisch setup guide")}).</li>
</ol>"""),
        ("settings", "Step 3: Recommended settings (only what ExoPanda documents)",
         f"""<p>ExoPanda's guides give very few numeric values, and we will not invent any. These are the settings the vendor actually specifies:</p>
<div class="table-wrap"><table><caption>ExoPanda Fisch macro settings that ExoPanda documents (checked December 3, 2026)</caption>
<thead><tr><th scope="col">Setting</th><th scope="col">What ExoPanda says</th><th scope="col">Source</th></tr></thead>
<tbody>
<tr><td>Windows display scaling</td><td><strong>Must be 100%.</strong> The Fisch macro refuses to start at any other scale.</td><td>{a(TROUBLE, "Fisch troubleshooting")}</td></tr>
<tr><td>Display resolution</td><td>Tuned around <strong>1920x1080</strong>. Other resolutions can work, but 1920x1080 is the first fix to try. Restart Roblox after changing it.</td><td>{a(TROUBLE, "Fisch troubleshooting")}</td></tr>
<tr><td>Rod type</td><td><strong>Normal Rods</strong> is the default. Use Custom Rods only for a rod in the dropdown. If your rod is not listed, switch back to Normal Rods.</td><td>{a(RODS, "Custom rods")}</td></tr>
<tr><td>Start key</td><td>Set in the <strong>main hub's Settings tab</strong>, not in the in-game macro UI. The macro-system guide lists F3 as the macro hotkey. On laptops, hold FN or rebind to a non-F-row key.</td><td>{a(SETUP, "Setup")}, {a(NOSTART, "start fix")}</td></tr>
<tr><td>Where each setting lives</td><td>Hub: Discord webhook, private server link, global hotkeys, theme. Macro UI: rod type, totems, appraisal, aquarium, custom rods.</td><td>{a(SETUP, "Setup")}</td></tr>
<tr><td>Auto aquarium</td><td>Fisch allows three aquarium foods, each usable and re-buyable once per hour, and the macro follows that cadence. Auto-claim is optional.</td><td>{a(AQUA, "Auto aquarium")}</td></tr>
<tr><td>Auto totems</td><td>Assign Sundial as the "day" totem and Aurora as the "night" totem. Aurora can only be activated at night.</td><td>{a(TOTEM, "Auto totems")}</td></tr>
<tr><td>Auto appraisal</td><td>You choose the fish's hotbar slot, a target weight and a target mutation (Shiny, Sparkling or none). Talk to the appraiser once first, then mark the "Can you appraise this fish?" and Yes buttons with the 3-second Select Zone countdown.</td><td>{a(APPR, "Auto appraisal")}</td></tr>
<tr><td>Private server and Auto Reconnect</td><td>Optional. A private server needs the full Roblox private server link. Auto Reconnect rejoins after a disconnect.</td><td>{a(SYSTEM, "Macro system")}</td></tr>
</tbody></table></div>
<p>Target weights, rod choices and totem counts are your call, and ExoPanda gives no recommended numbers for them. For which rod to equip, see our <a href="fisch-best-rods.html">best Fisch rods</a> list, which is separate from anything ExoPanda supports.</p>"""),
        ("start", "Step 4: Start and stop the macro",
         f"""<p>Stand near water and face it, then press your start key. ExoPanda says the macro UI hides itself so it does not get clicked, then the macro equips your rod, casts, watches for the shake prompt, clicks it and handles the reel minigame. It runs until you press the same key again, the game crashes or you leave Fisch ({a(SETUP, "setup guide")}).</p>
<p>Two safety habits we recommend that are our advice, not ExoPanda's: keep an instant way to stop it, and do not leave it running on an account you care about. A character that fishes perfectly for hours is easy for other players to report.</p>"""),
        ("fix", "Troubleshooting the ExoPanda Fisch macro",
         f"""<p>These are ExoPanda's documented fixes, in the order that fixes most reports:</p>
<ul>
<li><strong>The start key does nothing.</strong> Windows scaling is almost always the cause. Open Settings, System, Display, set Scale to 100%, then restart the macro from the hub ({a(NOSTART, "fix")}). On a laptop, hold FN or rebind the key.</li>
<li><strong>The reel bar drifts left or the catch is lost.</strong> Set Windows to 1920x1080 and 100% scaling, restart Roblox and relaunch the macro ({a(TROUBLE, "Fisch troubleshooting")}).</li>
<li><strong>The macro UI does not appear.</strong> Alt-tab to the hub and click Launch on the Home tab. If it still fails, check resolution and scaling.</li>
<li><strong>The hub says "In Roblox Menu" or "Unknown Game."</strong> Wait 10 to 15 seconds, then close just Roblox and rejoin, then fully quit ExoPanda and reopen it. Clicking X only hides ExoPanda to the system tray, so quit from the tray icon ({a(NODETECT, "fix")}).</li>
<li><strong>ERR-OFFSET.</strong> Your Roblox build is behind the live version. Update Roblox or turn on the bootstrapper, with the file-editing caveat above ({a(OFFSET, "fix")}).</li>
<li><strong>Engine log spamming codes like 0x1023, 0x1027 or 0x1028.</strong> ExoPanda cannot find Roblox, usually because it is the Microsoft Store version. Reinstall from roblox.com/download ({a(COMMON, "common issues")}).</li>
<li><strong>Antivirus flags it.</strong> ExoPanda says this is usually a heuristic false positive and that whitelisting its folder is the standard fix. That is the vendor's advice. Only do it for a file you downloaded from exopanda.com.</li>
<li><strong>A VPN, school or work network blocks it.</strong> ExoPanda's offset lookup can fail behind a firewall. Try without the VPN, or whitelist exopanda.com.</li>
</ul>"""),
        ("compare", "ExoPanda vs. other Fisch macros",
         f"""<p>A fair comparison, limited to what each tool's own page or a reliable write-up says. Ban risk is Fridge's reading of the sources and is never zero.</p>
<div class="table-wrap"><table><caption>Fisch macros compared (checked December 3, 2026)</caption>
<thead><tr><th scope="col">Tool</th><th scope="col">How it works</th><th scope="col">Setup and extras</th><th scope="col">Ban-risk notes</th></tr></thead>
<tbody>
<tr><td><strong>ExoPanda</strong></td><td>Says screen-based AI, image and color detection; third parties report an optional memory mode</td><td>Installer, hub, Windows and macOS, auto aquarium, totems, appraisal, custom rods, documented fixes</td><td>Terms put ban risk on you; memory mode is the reported concern</td></tr>
<tr><td>{a(ATH, "DeepFish ALPHA")}</td><td>AutoHotkey script that reacts to pixels and sends keystrokes; says it does not read memory</td><td>Needs AutoHotkey v1.1, a GitHub script and a matching Roblox UI Navigation key; Windows only; basic fishing loop</td><td>Players say it is not a memory reader ({a(R_DEEP, "thread")}); still automation</td></tr>
<tr><td>{a(DOT, "Fisch Macro v11")}</td><td>Older AutoHotkey script</td><td>AutoHotkey v1.1, Windows only, known rod limits; Dot Esports says download at your own risk</td><td>Old scripts can break after game updates</td></tr>
<tr><td>{a(GH_FREEW, "freew-w Fisch-Macro")}</td><td>Open-source; its FAQ says it does not read or modify Roblox's memory</td><td>Windows only, GUI, auto shake, auto bar minigame, auto sell; repository archived</td><td>Open source you can inspect; archived, so no updates</td></tr>
<tr><td>{a(GH_FEMPOOF, "FemPoof fisch-macro")}</td><td>Closed-source Windows .exe that tracks the catch bar from screen capture</td><td>License keys and a premium tab; its README warns tools may violate Roblox's Terms</td><td>Closed source, so you cannot inspect it</td></tr>
<tr><td>OpenMacro XTernal and Swift</td><td>Players on {a(R_PSA, "r/FischRoblox")} say XTernal contains memory-reading code</td><td>Not covered here</td><td>Players report bans and call them exploits. Fridge cannot confirm</td></tr>
</tbody></table></div>
<p><strong>Where ExoPanda comes out ahead:</strong> breadth of features, documentation and support. <strong>Where it does not:</strong> it is not open source, it asks you to trust a vendor, and the memory-mode reports are a real question mark. A simple input-only script like the open-source options is easier to audit, with fewer features. Neither kind is approved by Roblox.</p>"""),
        ("compare-next", "Is ExoPanda the right choice for you?",
         """<ul>
<li><strong>Choose ExoPanda</strong> if you want the aquarium, totem and appraisal automation, you want documentation and you accept the account risk.</li>
<li><strong>Choose a simple open-source script</strong> if you want to read the code and only need the basic loop.</li>
<li><strong>Choose none of them</strong> if the account matters to you. Fish yourself and redeem our checked <a href="fisch-codes.html">Fisch codes</a>.</li>
</ul>
<p>Whatever you pick, never share it in Fisch's Discord, and never let a tool see your Roblox password."""+"</p>"),
    ],
    faq=[
        ("Is the ExoPanda Fisch macro free?",
         "ExoPanda's downloads page says the download is free, and its homepage advertises a free version with no account required. Check the official downloads page for current pricing before you install."),
        ("Where do I download the ExoPanda Fisch macro?",
         "Only from exopanda.com, which ExoPanda says is the single official source. Type the address yourself, avoid mirrors and YouTube links, and scan the installer before you run it."),
        ("Is the ExoPanda Fisch macro safe or bannable?",
         "It can be bannable. Roblox has no exception for macros, ExoPanda's terms leave ban risk with you, and Fisch players report that memory-reading macros are treated as exploits. Fridge cannot call it safe or undetectable."),
        ("Does ExoPanda have an auto shake and auto reel for Fisch?",
         "Yes. ExoPanda's Fisch guide lists auto cast, perfect cast, auto shake and auto reel, plus auto aquarium, auto totems and auto appraisal."),
        ("Why does the ExoPanda Fisch macro not start?",
         "Windows display scaling that is not 100% is the most common cause, since ExoPanda blocks the Fisch macro from starting. Also check the start key in the hub's Settings tab and, on laptops, the FN key."),
        ("What resolution does the ExoPanda Fisch macro need?",
         "ExoPanda says the macro is tuned around 1920x1080 at 100% Windows scaling. Other resolutions can work, but 1920x1080 is the first thing to try if something breaks."),
        ("Does ExoPanda work on Mac for Fisch?",
         "ExoPanda offers a macOS app for macOS 11 or later, per its downloads page. Its Fisch setup and troubleshooting guides are written for Windows, so Fridge has not confirmed Fisch behavior on Mac."),
        ("Can I share the ExoPanda macro in the Fisch Discord?",
         "No. Fisch's Macro Sharing rule bans sharing, linking, asking for or showing off macros in its server, and breaking it can lead to a Discord ban and a game ban."),
        ("Is ExoPanda better than DeepFish for Fisch?",
         "ExoPanda has more features and documentation. DeepFish is a simpler AutoHotkey script that players say does not read memory. Neither is approved by Roblox, so better depends on the features you want and the risk you accept."),
    ],
    sources=[
        ("ExoPanda downloads (official)", EXO_DL),
        ("ExoPanda: How to set up the Fisch macro", SETUP),
        ("ExoPanda: Fisch macro troubleshooting", TROUBLE),
        ("ExoPanda: Custom rods for the Fisch macro", RODS),
        ("ExoPanda: Auto aquarium", AQUA),
        ("ExoPanda: Auto totems", TOTEM),
        ("ExoPanda: Auto appraisal", APPR),
        ("ExoPanda: How to install ExoPanda", INSTALL),
        ("ExoPanda: How to use the macro system", SYSTEM),
        ("ExoPanda: Common issues", COMMON),
        ("ExoPanda: Fix ERR-OFFSET", OFFSET),
        ("ExoPanda: Fix not detecting game", NODETECT),
        ("ExoPanda: Fix macro not starting", NOSTART),
        ("ExoPanda: How the bootstrapper works", BOOT),
        ("ExoPanda: How ExoPanda works", HOW),
        ("Dot Esports: How to macro in Fisch (quotes Fisch's Discord Macro Sharing rule)", DOT),
        ("r/FischRoblox: Fisch new rules regarding to the macros (Oct 2026)", R_RULES),
        ("r/FischRoblox: Macro bannable? (Oct 2026)", R_DEEP),
        ("r/FischRoblox: Is ExoPanda macro bannable? (Jun 2026)", R_EXO),
        ("r/FischRoblox: Fisch Macro PSA (Sep 2026)", R_PSA),
        ("RobloxMacros.com: ExoPanda Fisch macro guide (third party)", RM_EXO),
        ("All Things How: DeepFish ALPHA setup", ATH),
        ("GitHub: freew-w Fisch-Macro README (archived)", GH_FREEW),
        ("GitHub: FemPoof fisch-macro README", GH_FEMPOOF),
        ("Roblox DevForum: An Update on Automated Action Against Modified Clients", MODCLIENT),
        ("Fridge: Is macroing allowed in Fisch?", "is-macroing-allowed-in-fisch.html"),
        ("Fridge: Is ExoPanda safe?", "is-exopanda-safe.html"),
    ],
    extra_body=exo_cta("Get ExoPanda (official site)").join(['<h2 id="get">Get ExoPanda, carefully</h2>\n<p>Ready? Use only the official link, scan the file, accept the ban risk and keep the bootstrapper\'s file-editing features off.</p>\n','\n']),
)
G["modified"] = "2026-12-03"
