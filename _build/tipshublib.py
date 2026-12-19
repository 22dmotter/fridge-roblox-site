"""Roblox Tips hub (tag-tips.html), rebuilt December 19, 2026.

The old tag page only listed cards, so the substance gate set it to noindex while every page's top-nav
"Tips" link, the Tips breadcrumbs and the Tips card tags still pointed at it. This rebuild turns it into a
grouped hub of the indexed Roblox tips and how-to guides, with its own written intro for each group.
Every card links to an indexable page; blurbs summarise what that page covers."""

UPDATED_ISO = "2026-12-19"
UPDATED_HUMAN = "December 19, 2026"
UPDATED_TZ = "T13:45:00-05:00"

TITLE = "Roblox Tips Hub: Settings, Privacy, Account & Avatar Help"
DESC = ("Roblox tips hub from Fridge: fix lag and FPS, stay private, recover accounts, style your avatar, "
        "use gift cards and level up faster in games. Browse the tips.")
H1 = "Roblox Tips Hub"

LEAD = ("Roblox has hundreds of settings, menus and small rules, and most of them are not explained inside the app. "
        "This hub gathers the Fridge guides that answer the questions players ask most: why a game stutters, how to "
        "hide your online status, what to do after a hacked account, and how to make an avatar look the way you want. "
        "The guides are sorted by topic below, so you can jump straight to the group that matches your problem. "
        "Each card opens the full guide, which lists the steps for PC, mobile and console where they differ.")

# (id, heading, [paragraphs], [(slug, title, blurb, image or None)])
def _img(slug, ext="png"):
    return f"assets/thumbs/{slug}.{ext}"

SECTIONS = [
 ("performance", "Performance, FPS and Settings",
  ["If Roblox feels choppy or slow to load, start here. These guides separate network lag from graphics lag, "
   "show which in-game settings actually change frame rate, and explain what happened to third-party FPS unlockers "
   "and shader tools after Roblox tightened its anti-cheat. They also cover safe ways to stay in a game while you "
   "are away from the keyboard, and how to keep more than one account open without tripping an error."],
  [("unlock-fps-roblox", "How to Unlock FPS in Roblox",
    "Finding the frame rate option in the Roblox menu, the limit it can reach, and what replaced the old unlocking tools.", _img("unlock-fps-roblox")),
   ("fix-roblox-lag", "How to Fix Roblox Lag",
    "How to tell whether the problem is your connection, your graphics settings or your device, and what to change for each.", _img("fix-roblox-lag")),
   ("roblox-shaders", "Roblox Shaders and ReShade",
    "Whether shaders are allowed, why popular shader tools broke, and the built-in options that improve graphics safely.", _img("roblox-shaders")),
   ("bloxstrap-guide", "Bloxstrap Guide",
    "What this launcher for Roblox can still change, how to install it, and how to download it from a trustworthy source.", _img("bloxstrap-guide")),
   ("how-to-afk-in-roblox", "How to AFK in Roblox Safely",
    "How the idle disconnect works, which games offer their own AFK features, and why automated clicking tools are risky.", _img("how-to-afk-in-roblox")),
   ("run-multiple-roblox-accounts", "Multiple Roblox Accounts at Once",
    "The official account switcher, running one account per device, the common launch error, and the rules to respect.", _img("run-multiple-roblox-accounts"))]),

 ("privacy", "Privacy, Friends and Safety",
  ["These guides help you control who can see you, who can join you and who can talk to you. They walk through "
   "hiding your online status, adding Trusted Friends, joining someone who is not on your friends list, turning on "
   "voice chat, reporting bad behavior, and the parental controls a grown-up can set for a younger player."],
  [("how-to-appear-offline-roblox", "How to Appear Offline on Roblox",
    "Turn off your online status, hide the experience you are in, and stop activity updates on any device.", _img("how-to-appear-offline-roblox")),
   ("add-trusted-friends-roblox", "How to Add Trusted Friends",
    "The age check, the ways to send or accept a Trusted Friend request, parent approval, and how to remove one.", _img("add-trusted-friends-roblox")),
   ("join-someone-roblox-without-friends", "Join Someone Without Being Friends",
    "Using the Join button on another player's profile, the privacy setting that controls it, and private server links.", _img("join-someone-roblox-without-friends")),
   ("how-to-turn-on-voice-chat-roblox", "How to Turn On Voice Chat",
    "The age check voice chat needs, where the setting is, console steps, and fixes when voice chat does not appear.", _img("how-to-turn-on-voice-chat-roblox", "webp")),
   ("how-to-report-a-player-on-roblox", "How to Report a Player",
    "The official report steps inside games and chat, plus how to report a game or item and how blocking works.", _img("how-to-report-a-player-on-roblox")),
   ("roblox-parental-controls-guide", "Roblox Parental Controls",
    "Linking a parent account and setting content maturity, chat limits, spending limits, screen time and visibility.", _img("roblox-parental-controls-guide"))]),

 ("account", "Account Help and Recovery",
  ["Account problems are stressful, so these guides stick to the official routes. They show how to read your "
   "account status, how to get back in after a forgotten password or a hack, how to delete an account for good, "
   "and how age checks affect which features you can use."],
  [("check-roblox-account-status", "Check Your Roblox Account Status",
    "Where to see warnings, bans and appeals, how to read your standing, and how long you have to appeal.", _img("check-roblox-account-status")),
   ("recover-roblox-account", "Roblox Account Recovery",
    "Resetting a password, locking down a hacked account, contacting support, and spotting recovery scams.", _img("recover-roblox-account")),
   ("delete-roblox-account", "How to Delete Your Roblox Account",
    "Closing an account for good through Roblox, the lighter option of deactivating it, and what becomes of any Robux still on it.", _img("delete-roblox-account")),
   ("roblox-age-verification", "How to Verify Your Age",
    "Verifying with a selfie or ID, what each age group unlocks, and how to fix a wrong age estimate.", _img("roblox-age-verification", "webp"))]),

 ("avatar", "Avatar, Outfits and Items",
  ["Your avatar is how other players see you. This group covers outfit ideas, emotes, wearing several accessories "
   "of the same type, changing your username, and finding items that cost nothing or have gone off sale."],
  [("roblox-avatar-ideas", "Roblox Avatar Ideas",
    "A set of looks you can copy, including low-cost builds and popular aesthetics, with notes on keeping a finished outfit.", _img("roblox-avatar-ideas")),
   ("how-to-emote-roblox", "How to Emote on Roblox",
    "Opening the emote wheel, chat emote commands, equipping emotes, and fixing emotes that will not play.", _img("how-to-emote-roblox")),
   ("equip-multiple-accessories-roblox", "Equip Multiple Accessories",
    "Using the Avatar Editor's advanced options and asset IDs to stack accessories, with fixes for common errors.", _img("equip-multiple-accessories-roblox")),
   ("how-to-change-roblox-username", "How to Change Your Username",
    "The steps on PC and mobile, what a username change costs, naming rules, and free display names.", _img("how-to-change-roblox-username")),
   ("how-to-get-free-items-roblox", "How to Get Free Items on Roblox",
    "The Marketplace free filter, free items made by Roblox, free limiteds, and scams that pretend to give items away.", _img("how-to-get-free-items-roblox")),
   ("how-to-get-off-sale-roblox-items", "How to Get Off-Sale Items",
    "Buying limiteds from resellers, trading safely, reading recent average price, and when items come back.", _img("how-to-get-off-sale-roblox-items"))]),

 ("robux", "Gift Cards, Robux and Communities",
  ["Gift cards are a common way to get Robux, and Communities (the new name for groups) are where many players "
   "meet. These guides cover buying and redeeming cards, and joining or leaving a Community."],
  [("redeem-roblox-gift-card", "How to Redeem a Roblox Gift Card",
    "Entering the PIN on the redeem page, turning credit into Robux, and fixing a PIN that is rejected.", _img("redeem-roblox-gift-card")),
   ("roblox-gift-card-guide", "Where to Buy Roblox Gift Cards",
    "Official retailers, digital versus physical cards, bonus offers, and scams to avoid.", _img("roblox-gift-card-guide")),
   ("how-to-join-a-roblox-group", "How to Join a Roblox Community",
    "Finding a Community, joining or sending a request, verification rules, leaving, and starting your own.", _img("how-to-join-a-roblox-group"))]),

 ("creators", "Creating on Roblox",
  ["For players who build or make videos, these guides explain how to upload audio for use in an experience "
   "and how to design thumbnails for free with the right sizes."],
  [("how-to-upload-audio-to-roblox", "How to Upload Audio to Roblox",
    "Uploading from the Creator Dashboard, waiting for processing, and copying the asset ID.", _img("how-to-upload-audio-to-roblox", "webp")),
   ("make-roblox-thumbnails", "How to Make Roblox Thumbnails",
    "Making thumbnails for free with Roblox Studio and Photopea, with sizes for YouTube and game pages.", _img("make-roblox-thumbnails"))]),

 ("games", "Game Tips: Speed, XP and Beginner Guides",
  ["Some tips only make sense inside one game. This group keeps the quick progression guides for Steal an Egg "
   "and Scrooms together with beginner guides for Throw Food For Animals and 99 Nights in the Forest, plus a "
   "general guide to leveling up faster across several popular games."],
  [("steal-an-egg-speed-guide", "How to Gain Speed Fast in Steal an Egg",
    "Which upgrades raise your Speed stat, how trails boost it, and the timing trick that helps you move faster.", "https://i.ytimg.com/vi/iqPQE1lD18s/hqdefault.jpg"),
   ("steal-an-egg-win-races", "How to Win Races in Steal an Egg",
    "When the race portal opens, what each race item does, boost pads, trophies and racer unlocks.", "https://i.ytimg.com/vi/kDdNVaI3eoY/hqdefault.jpg"),
   ("scrooms-level-up-fast", "How to Level Up Fast in Scrooms",
    "The main sources of experience, a repeatable catching loop, and which quests give the biggest XP rewards.", "https://i.ytimg.com/vi/uRHKZNOa7jA/hqdefault.jpg"),
   ("how-to-level-up-fast-in-roblox", "How to Level Up Fast in Roblox",
    "XP habits that work in any game, with examples from Blox Fruits, Adopt Me and DOORS.", _img("how-to-level-up-fast-in-roblox")),
   ("throw-food-for-animals-guide", "Throw Food For Animals Beginner Guide",
    "Training Throw Power, unlocking zones and foods, placing animals for cash, and Server Luck.", _img("throw-food-for-animals-guide")),
   ("99-nights-in-the-forest-guide", "99 Nights in the Forest Beginner Guide",
    "Fueling the campfire, stunning the Deer, trading with the Pelt Trader and upgrading your bench.", _img("99-nights-in-the-forest-guide"))]),
]

HOW = ("Every guide linked here is checked against official Roblox help pages or at least two independent sources, "
       "and shows the date it was last updated. Roblox changes menus often, so if a button has moved since our last "
       "check, the <a href=\"editorial-policy.html\">editorial policy</a> explains how to send a correction.")


def all_cards():
    return [c for s in SECTIONS for c in s[3]]


def _card(c, esc):
    slug, title, blurb, img = c
    art = ""
    if img:
        art = (f'<a class="eh-art" href="{slug}.html" tabindex="-1" aria-hidden="true">'
               f'<img src="{img}" alt="" loading="lazy" decoding="async" width="480" height="270"></a>')
    return (f'<article class="eh-card{"" if img else " eh-noart"}">{art}'
            f'<div class="eh-b"><h3><a href="{slug}.html">{esc(title)}</a></h3><p>{esc(blurb)}</p></div></article>')


def body(esc, crumbs="{CRUMBS}"):
    n = len(all_cards())
    jumps = "".join(f'<li><a href="#{sid}">{esc(h)}</a></li>' for sid, h, _, _ in SECTIONS)
    secs = []
    for sid, h, paras, cards in SECTIONS:
        ps = "".join(f"<p>{p}</p>" for p in paras)
        secs.append(f'<section class="eh-sec" id="{sid}" aria-labelledby="{sid}-h">\n<h2 id="{sid}-h">{esc(h)}</h2>\n{ps}\n'
                    f'<div class="eh-grid">{"".join(_card(c, esc) for c in cards)}</div>\n</section>')
    return f"""<div class="wrap eh th">
{crumbs}
<h1>{H1}</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · <strong>Last updated: <time datetime="{UPDATED_ISO}">{UPDATED_HUMAN}</time></strong> · {n} guides</p>
<p class="eh-lead">{LEAD}</p>
<nav class="th-jump" aria-label="Tips topics"><ul>{jumps}</ul></nav>

{"".join(secs)}

<section class="eh-sec" aria-labelledby="th-how-h">
<h2 id="th-how-h">How We Check These Tips</h2>
<p>{HOW}</p>
</section>

<p class="eh-more">More to browse: <a href="guides.html">All blog posts</a> · <a href="tag-codes.html">Roblox Codes</a> · <a href="tag-events.html">Roblox Events</a> · <a href="roblox-items.html">Roblox Items</a> · <a href="tag-macro.html">Roblox Macros</a></p>
</div>"""


def ld(base):
    cards = all_cards()
    return [{"@context": "https://schema.org", "@type": "CollectionPage", "name": H1, "description": DESC,
             "url": base + "tag-tips.html", "dateModified": UPDATED_ISO + UPDATED_TZ, "inLanguage": "en",
             "mainEntity": {"@type": "ItemList", "numberOfItems": len(cards), "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "url": base + c[0] + ".html", "name": c[1]} for i, c in enumerate(cards)]}}]


CSS = r"""
/* ===== Tips hub (tipshublib.py) ===== */
.th-jump{margin:16px 0 30px}
.th-jump ul{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.th-jump a{display:inline-block;padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--bg2);font-size:.88rem;font-weight:600;text-decoration:none;color:var(--txt)}
.th-jump a:hover{border-color:var(--acc);color:var(--acc)}
.th .eh-sec{scroll-margin-top:80px}
"""
