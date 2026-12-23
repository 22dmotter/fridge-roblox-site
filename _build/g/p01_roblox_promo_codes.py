# Dedicated Roblox platform promo codes page (codes redeemed at roblox.com/redeem).
# Code statuses checked December 12, 2026 against CodesHub (Dec 12), AndroidHire (Dec 9),
# Pro Game Guides (Dec 3), AppsAPK (Dec 3) and Gaming Route (Nov 4).
CHECKED = "December 12, 2026"
CHECKED_ISO = "2026-12-12"

def _code(code, status):
    old = {"off": " is-old", "maybe": " is-maybe"}.get(status, "")
    return (f'<span class="cx-code{old}"><code class="code-{status}">{code}</code>'
            f'<button type="button" class="cx-copy" data-copy="{code}" aria-label="Copy code {code}" hidden>Copy</button></span>')

def _table(caption, rows, status, label):
    body = "".join(
        f'<tr><td>{_code(c, status)}</td><td>{r}</td><td><span class="status-{status}">{label}</span></td><td>{n}</td></tr>'
        for c, r, n in rows)
    return f'''<div class="table-wrap"><table>
<caption>{caption}</caption>
<thead><tr><th scope="col">Code</th><th scope="col">Reward</th><th scope="col">Status</th><th scope="col">Notes</th></tr></thead>
<tbody>{body}</tbody></table></div>'''

WORKING = [("SPIDERCOLA", "Spider Cola shoulder pet", "No end date announced. Redeem once per account at roblox.com/redeem.")]
DISPUTED = [
    ("FREENGNBOI", "Nguyễn Boi avatar bundle", "Released December 19, 2024. Pro Game Guides lists it as expired; other trackers still disagree."),
    ("FREENGNGON", "Nguyễn Gon avatar bundle", "Released December 19, 2024. Listed as expired by Pro Game Guides, while some lists still show it."),
    ("TWEETROBLOX", "The Bird Says shoulder pet", "One reference dates it as deactivated on June 2, 2025. A few lists still call it active."),
]
EXPIRED = [
    ("FREETARGETSANTA2022", "Upside Down Santa shoulder pet", "Retail partner code"),
    ("FREEAMAZONFOX2022", "Fire Fox shoulder pet", "Retail partner code"),
    ("ROBLOXEDU2021", "Dev Deck", "Education event code"),
    ("AMAZONFRIEND2021", "Snow Friend", "Retail partner code"),
    ("KROGERDAYS2021", "Golf Shades", "Retail partner code"),
    ("TWEET2MIL", "Socialsaurus Flex Hat", "Social media milestone code"),
    ("SPIRIT2020", "Spirit Day 2020 Shoulder Friends", "Event code"),
]

G = dict(
slug="roblox-promo-codes",
title="Roblox Promo Codes (December 2026): 1 Working Code",
h1="Roblox Promo Codes (December 2026): Working, Expired and Disputed",
desc="Roblox promo codes for December 2026: SPIDERCOLA is the only working code from Roblox itself, for the Spider Cola shoulder pet. See expired codes. Copy it.",
cat="Codes", game="Roblox", date="2026-12-08", modified="2026-12-12", videos=[],
ld_type="Article",
kw_primary="roblox promo codes",
kw_secondary=["roblox promo codes december 2026","roblox promo code","spidercola","roblox redeem code","roblox promotional codes"],
related=["roblox-codes-november-2026","how-to-get-free-items-roblox","redeem-roblox-gift-card","catalog-avatar-creator-codes"],
sources=[
    ("Roblox Support: How Do I Redeem a Promo Code?", "https://en.help.roblox.com/hc/en-us/articles/360029650831-How-Do-I-Redeem-a-Promo-Code"),
    ("Pro Game Guides: Roblox Promo Codes (updated December 3, 2026)", "https://progameguides.com/roblox/roblox-promo-codes/"),
    ("CodesHub: Roblox Promo Codes (updated December 12, 2026)","https://getrobloxcodes.com/roblox-promo-codes"),
    ("Gaming Route: Roblox Promo Codes (checked November 4, 2026)","https://gamingroute.com/roblox-promo-codes/"),
    ("AppsAPK: Roblox Promo Codes (December 3, 2026)","https://www.appsapk.com/roblox-promo-codes/"),
    ("AndroidHire: Roblox Promo Codes (updated December 9, 2026)","https://www.androidhire.com/roblox-promo-codes"),
],
faq=[
 ("What Roblox promo codes work right now?", "As of December 12, 2026, SPIDERCOLA is the only platform promo code that the trackers we checked agree on. It gives the Spider Cola shoulder pet and is redeemed at roblox.com/redeem."),
 ("Can you get free Robux from a Roblox promo code?", "No. According to Roblox, nobody can hand out Robux through a code, so free Robux codes don't exist. Promo codes only unlock avatar items like accessories, pets or bundles, and offers of Robux from a generator or survey are scams."),
 ("Where do I redeem a Roblox promo code?", "In a web browser, sign in at roblox.com/redeem, paste the code and press Redeem. The older roblox.com/promocodes address forwards to the same page. The item then appears in your avatar inventory."),
 ("Why does my promo code say invalid?", "Most often the code has expired, you already redeemed it on this account, you typed it with different capital letters, or it belongs to a specific game or experience and not to the website redeem page."),
 ("Are promo codes the same as gift cards?", "No. A gift card is bought with money and adds Robux or a subscription to your account. A promo code is free and gives a cosmetic item. Both are entered on roblox.com/redeem."),
 ("When will Roblox release new promo codes?", "Nobody knows. Roblox releases platform promo codes rarely and without a schedule, usually around partnerships or events. The last new ones were the two Nguyễn bundle codes in December 2024."),
],
body="""
<p class="lead">Looking for <strong>Roblox promo codes</strong> that work in December 2026? As of <time datetime="2026-12-12">December 12, 2026</time>, only one platform promo code is confirmed: <code>SPIDERCOLA</code>, which unlocks the Spider Cola shoulder pet. You redeem it on Roblox's own website, not inside a game. Below are the working code, the codes trackers disagree about, a list of notable expired codes, and the steps to redeem.</p>

<h2 id="active">Working Roblox Promo Codes (December 2026)</h2>
""" + _table("Working Roblox platform promo codes, checked December 12, 2026", WORKING, "on", "Working") + """
<p>CodesHub (checked December 12), AndroidHire (updated December 9), Pro Game Guides (updated December 3), AppsAPK (December 3) and Gaming Route (November 4) all list SPIDERCOLA as the only site-wide promo code that still works. None of them found a newer platform code, and Roblox has not released one since the Nguyễn bundle codes in December 2024. Copy the code with the button, then paste it on the redeem page.</p>

<h2 id="disputed">Disputed Roblox Promo Codes</h2>
<p>These three codes appear as working on some lists and as expired on others, so we don't count them as working. Trying one is harmless, but don't expect a reward.</p>
""" + _table("Disputed Roblox promo codes, checked December 12, 2026", DISPUTED, "maybe", "Disputed") + """

<h2 id="expired">Expired Roblox Promo Codes</h2>
<p>Most platform promo codes came from retail partners and events between 2019 and 2022, and all of those have ended. These are some of the best known. They are listed so you can see at a glance that an old list is out of date.</p>
""" + _table("Notable expired Roblox promo codes", EXPIRED, "off", "Expired") + """

<h2 id="redeem">How to Redeem Roblox Promo Codes</h2>
<ol class="steps">
<li><strong>Sign in</strong> to the Roblox account that should receive the item.</li>
<li>Open <strong><a href="https://www.roblox.com/redeem" rel="noopener" target="_blank">roblox.com/redeem</a></strong> in a web browser. Typing roblox.com/promocodes takes you to the same page.</li>
<li>Paste <code>SPIDERCOLA</code> into the box. Codes are case-sensitive, so keep the capital letters.</li>
<li>Press <strong>Redeem</strong>. A success message means the item is in your inventory.</li>
<li>Open the Avatar Editor and put the Spider Cola shoulder pet on.</li>
</ol>
<p>Use a browser rather than the mobile app. Gaming Route notes that Roblox's help pages say the standard app and consoles can't redeem codes, with the Samsung Galaxy app as the exception. On a phone, open the redeem page in the browser instead.</p>

<h2 id="types">Promo Codes vs Game Codes vs Gift Cards vs Free Robux</h2>
<div class="table-wrap"><table>
<caption>Four things people call "Roblox codes"</caption>
<thead><tr><th scope="col">Type</th><th scope="col">Who releases it</th><th scope="col">Where you enter it</th><th scope="col">What you get</th></tr></thead>
<tbody>
<tr><td><strong>Platform promo code</strong></td><td>Roblox itself</td><td>roblox.com/redeem</td><td>A free avatar item, such as the Spider Cola shoulder pet</td></tr>
<tr><td><strong>Game code</strong></td><td>The developer of one game</td><td>A code box inside that game</td><td>In-game currency, boosts or items for that game only</td></tr>
<tr><td><strong>Experience promo code</strong></td><td>Roblox, for its own experiences Island of Move and Mansion of Wonder</td><td>Inside that experience</td><td>Avatar items, not on the website redeem page</td></tr>
<tr><td><strong>Gift card</strong></td><td>Sold by stores and Roblox</td><td>roblox.com/redeem</td><td>Robux or a subscription you paid for</td></tr>
</tbody></table></div>
<p><strong>Free Robux codes don't exist.</strong> Roblox says so, and no promo code has ever given Robux. Sites that ask you to log in, fill in surveys or download a "generator" to get Robux are scams. If you want Robux, the legitimate routes are buying it, a gift card, or earning it as a creator. Our <a href="redeem-roblox-gift-card.html">Roblox gift card guide</a> covers the gift card side.</p>
<p>The Island of Move and Mansion of Wonder codes are real Roblox codes, but they are entered inside those experiences. Lists also disagree on whether they still work, so we keep them off the working table here. For codes from individual games, use the <a href="roblox-codes-november-2026.html">Roblox codes hub</a>.</p>
<div class="callout"><strong>Free items without a promo code:</strong> Promo codes are not the only way to get free avatar items this month. The <a href="roblox-giftsplosion-2026.html">Roblox Giftsplosion 2026 event</a> runs from December 17 to December 31, 2026, and every reward in it costs 0 Robux. You can browse those rewards in the <a href="roblox-items.html">Roblox Items hub</a>, and the <a href="tag-events.html">Roblox Events hub</a> shows which other holiday events are still running.</div>

<h2 id="not-working">Why a Roblox Promo Code Isn't Working</h2>
<ul>
<li><strong>It expired.</strong> Promo codes can end without an announcement. If the code is in the expired or disputed table, this is the likely reason.</li>
<li><strong>You already used it.</strong> Each promo code works once per account. If you already own the item, the page may say the code was already redeemed.</li>
<li><strong>Capital letters or spaces.</strong> Copy the code with the button instead of typing it, and check for a space at the end.</li>
<li><strong>Wrong place.</strong> A game code won't work on roblox.com/redeem, and a platform promo code won't work inside a game.</li>
<li><strong>Wrong account.</strong> Make sure you are signed in to the account you want the item on.</li>
<li><strong>App limitations.</strong> If the app has no redeem screen, use a browser.</li>
</ul>

<h2 id="how-we-check">How We Check These Codes</h2>
<p>We compare several dated promo code lists and only call a code working when at least two independent sources agree. When sources conflict, the code goes in the disputed table. Codes that only one site lists are left out. We last checked on <time datetime="2026-12-12">December 12, 2026</time>. Found a change? <a href="contact.html">Send us a correction</a>.</p>
<script src="assets/codes-hub.js" defer></script>
""")
