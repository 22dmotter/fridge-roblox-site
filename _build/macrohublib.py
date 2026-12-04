"""Macro landing page (tag-macro.html) and the shared '#1 Recommended: ExoPanda' feature block.
Only verified facts: vendor statements are attributed to ExoPanda; nothing here is a Fridge safety guarantee.
Images are published by exopanda.com, credited 'Image: exopanda.com'. The CTA URL, rel and disclosure come from macrolib."""
import html as _html
import re
import macrolib as ML

MH_MOD = "2026-12-03"
MH_MOD_HUMAN = "December 3, 2026"
IMG_DIR = "assets/exopanda/"
HUB_IMG = IMG_DIR + "exopanda-hub.webp"
LOGO_IMG = IMG_DIR + "exopanda-logo.webp"
BANNER_IMG = IMG_DIR + "exopanda-fisch-banner.webp"
HUB_ALT = "Screenshot of the ExoPanda hub's Home tab showing app tiles for Auto Clicker, Recorder and Roblox game macros, a Quick Info panel and suggested guides"
LOGO_ALT = "ExoPanda logo: a panda wearing sunglasses"
BANNER_ALT = "ExoPanda's Fisch banner: a panda standing in snow in Roblox Fisch"

CSS = r"""
/* ===== Macro landing + #1 pick feature block (mx-) ===== */
.mx-feat{position:relative;background:linear-gradient(135deg,#15222e 0,#101821 60%);border:1px solid rgba(255,176,32,.38);border-radius:18px;box-shadow:var(--sh);padding:22px;margin:0;display:grid;gap:22px;grid-template-columns:1fr;overflow:hidden}
.mx-feat:before{content:"";position:absolute;inset:0 0 auto 0;height:3px;background:linear-gradient(90deg,var(--acc),var(--acc2),transparent)}
.mx-badge{display:inline-flex;align-items:center;margin:0 0 12px;border-radius:999px;padding:6px 13px 6px 11px;background:#a36b0c;box-shadow:inset 0 0 0 1px rgba(26,16,0,.4),0 1px 2px rgba(0,0,0,.25)}
.mx-badge-txt{display:inline-flex;align-items:center;gap:7px;font-size:.78rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;line-height:1;background-image:linear-gradient(90deg,#9f1239,#c2410c,#a16207,#15803d,#0e7490,#4338ca,#6d28d9,#9f1239);background-size:200% 100%;background-position:0% 50%;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;animation:mx-rainbow 5s linear infinite;filter:drop-shadow(0 1px 0 #1a1000) drop-shadow(0 -1px 0 #1a1000) drop-shadow(1px 0 0 #1a1000) drop-shadow(-1px 0 0 #1a1000)}
@keyframes mx-rainbow{to{background-position:-200% 50%}}
.mx-id{display:flex;align-items:center;gap:14px;margin:0 0 10px}
.mx-id img{width:64px;height:64px;border-radius:16px;background:#fff;object-fit:contain;padding:4px;box-shadow:var(--sh);flex:none}
.mx-feat h2,.mx-feat h3.mx-t{margin:0;font-size:clamp(1.35rem,3.6vw,1.8rem);line-height:1.15;letter-spacing:-.02em;font-weight:800}
.mx-feat p{margin:0 0 12px;color:#cbd8e3}
.mx-feat .mx-sub{color:var(--mut);font-size:.9rem;margin:2px 0 0}
.mx-checks{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:7px}
.mx-checks li{position:relative;padding-left:26px;color:#dbe6ee;font-size:.96rem;line-height:1.45}
.mx-checks li:before{content:"";position:absolute;left:2px;top:.28em;width:15px;height:15px;border-radius:50%;background:rgba(95,214,138,.16) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='m4 8.4 2.5 2.4L12 5.4' fill='none' stroke='%235fd68a' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/100% no-repeat}
.mx-cta{display:flex;flex-wrap:wrap;gap:10px;margin:4px 0 10px}
.mx-cta .btn{margin:0}
.mx-disc{font-size:.82rem;color:var(--mut);margin:0!important;max-width:62ch}
.mx-fig{margin:0;min-width:0}
.mx-fig img{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--hl2);background:#0b1118;box-shadow:0 10px 30px rgba(0,0,0,.45)}
.mx-fig figcaption{font-size:.8rem;color:var(--mut);margin-top:8px;line-height:1.4}
.mx-fig figcaption b{color:#cbd8e3}
.mx-fig.small{margin-top:14px;max-width:340px}
.mx-fig.small img{box-shadow:none}
@media(min-width:900px){.mx-feat{grid-template-columns:minmax(0,1.02fr) minmax(0,1fr);padding:28px;gap:30px;align-items:center}}
/* why-grid */
.mx-why{display:grid;gap:12px;grid-template-columns:1fr;margin:0}
.mx-why>div{background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:16px 16px 14px;box-shadow:var(--sh)}
.mx-why h3{margin:0 0 6px;font-size:1.02rem}
.mx-why p{margin:0;color:#cbd8e3;font-size:.94rem}
.mx-why .src{display:block;margin-top:8px;font-size:.78rem;color:var(--mut)}
@media(min-width:700px){.mx-why{grid-template-columns:1fr 1fr}}
/* notices */
.mx-notices{display:grid;gap:12px;grid-template-columns:1fr}
.mx-notices .callout{margin:0;border-radius:12px;border:1px solid rgba(255,107,61,.35);border-left-width:4px;font-size:.93rem}
@media(min-width:900px){.mx-notices{grid-template-columns:1fr 1fr}}
.mx-notice-h{display:flex;align-items:center;gap:10px;margin:0 0 12px}
.mx-notice-h svg{width:22px;height:22px;flex:none;fill:none;stroke:#ff9a75;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
/* claim quotes (vendor statements, not testimonials) */
.mx-quotes{display:grid;gap:12px;grid-template-columns:1fr;margin:0}
.mx-q{margin:0;background:var(--card);border:1px solid var(--hl);border-left:3px solid var(--acc);border-radius:12px;padding:14px 16px;box-shadow:var(--sh);display:flex;flex-direction:column;gap:10px}
.mx-q blockquote{margin:0;color:#e6eef5;font-size:.98rem;line-height:1.5;quotes:"\201C" "\201D"}
.mx-q blockquote:before{content:open-quote;color:var(--acc);font-weight:800}.mx-q blockquote:after{content:close-quote;color:var(--acc);font-weight:800}
.mx-q figcaption{font-size:.8rem;color:var(--mut)}
.mx-q figcaption b{color:#cbd8e3}
@media(min-width:900px){.mx-quotes{grid-template-columns:repeat(2,1fr)}}
.mx-fine{font-size:.85rem;color:var(--mut);max-width:78ch}
/* comparison table */
.mx-cmp{margin:0}
.mx-cmp table{min-width:760px}
.mx-cmp tr.is-top td{background:rgba(255,176,32,.08)}
.mx-cmp tr.is-top td:first-child{box-shadow:inset 3px 0 0 var(--acc)}
.mx-pill{display:inline-block;font-size:.7rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--ink);background:var(--acc);border-radius:999px;padding:2px 8px;margin-left:6px;vertical-align:middle}
/* macro landing hero + mascot */
body.mxp .hh:before{background-image:url(exopanda/exopanda-fisch-banner.webp);background-position:center 30%;opacity:.38}
body.mxp .hh{padding-bottom:40px}
body.mxp .hh-row{display:grid;grid-template-columns:1fr;align-items:center;gap:8px 28px}
body.mxp .hh-in{max-width:720px}
.hh-mascot{display:flex;justify-content:center;align-items:flex-end;margin:4px 0 0}
.hh-mascot-art{display:block;width:108px;height:126px;animation:mx-float 6s ease-in-out infinite;filter:drop-shadow(0 14px 16px rgba(0,0,0,.42));transform-origin:50% 90%}
@keyframes mx-float{0%,100%{transform:translateY(0);filter:drop-shadow(0 12px 14px rgba(0,0,0,.4))}50%{transform:translateY(-10px);filter:drop-shadow(0 22px 20px rgba(0,0,0,.25))}}
@media(min-width:900px){
  body.mxp .hh-row{grid-template-columns:minmax(0,1fr) 280px;gap:12px 20px}
  body.mxp .hh-in{max-width:none}
  .hh-mascot{justify-content:flex-end;margin:0;align-self:center}
  .hh-mascot-art{width:260px;height:303px}
}
@media(prefers-reduced-motion:reduce){
  .mx-badge-txt{animation:none;background-position:20% 50%}
  .hh-mascot-art{animation:none;filter:drop-shadow(0 14px 16px rgba(0,0,0,.42))}
}
.mx-faq details{background:var(--card);border:1px solid var(--hl);border-radius:12px;padding:0 16px;margin:0 0 10px}
.mx-faq summary{cursor:pointer;font-weight:700;padding:13px 0;list-style:none}
.mx-faq summary::-webkit-details-marker{display:none}
.mx-faq summary:after{content:"+";float:right;color:var(--acc);font-weight:800}
.mx-faq details[open] summary:after{content:"\2212"}
.mx-faq details p{margin:0 0 14px;color:#cbd8e3}
.mx-sub-h{font-size:1.02rem;margin:22px 0 12px;color:#cbd8e3;font-weight:700}
"""

def cta_buttons(label="Get ExoPanda (official site)", guide=True, safe=False):
    g = '<a class="btn ghost" href="fisch-exopanda-macro.html">Read the full ExoPanda Fisch guide</a>' if guide else ""
    s = '<a class="btn ghost" href="is-exopanda-safe.html">Is ExoPanda safe?</a>' if safe else ""
    return (f'<div class="mx-cta"><a class="btn" href="{ML.EXO_CTA_URL}" rel="{ML.EXO_CTA_REL}" target="_blank">{label}</a>{g}{s}</div>'
            f'<p class="mx-disc">{ML.EXO_CTA_DISCLOSURE}</p>')

def feature_html(heading_tag="h2", hid="top-pick", sec_attrs="", compact=False):
    """The '#1 Recommended: ExoPanda' block. Used on tag-macro.html and best-roblox-macros.html."""
    fig2 = "" if compact else (
        f'<figure class="mx-fig small"><img src="{BANNER_IMG}" alt="{_html.escape(BANNER_ALT)}" loading="lazy" width="480" height="270">'
        f'<figcaption>ExoPanda\'s Fisch banner, one of its game guides. Image: exopanda.com</figcaption></figure>')
    return f"""<section class="mx-feat" id="{hid}" {sec_attrs} aria-labelledby="{hid}-h">
<div class="mx-copy">
<p class="mx-badge"><span class="mx-badge-txt"><span aria-hidden="true">★</span> #1 Recommended</span></p>
<div class="mx-id"><img src="{LOGO_IMG}" alt="{_html.escape(LOGO_ALT)}" width="64" height="64" loading="lazy"><div><{heading_tag} id="{hid}-h">ExoPanda: our top pick for Roblox macros</{heading_tag}><p class="mx-sub">Free third-party macro hub · Windows 10/11 · macOS listed on its downloads page</p></div></div>
<p>ExoPanda is the macro tool we recommend first, and the safest-sourced option we cover: it has an official site, published terms, a changelog and step-by-step guides, which is more than a random download link offers. That is why it ranks above random "free macro" files, key-system script hubs and executors on our list.</p>
<ul class="mx-checks">
<li>Automates a game's clicking loops from one hub, with Fisch, Sailor Piece, Grow a Garden, Shells and Bee Swarm macros listed on ExoPanda's news page, plus an auto clicker and recorder.</li>
<li>Per ExoPanda: screen-based detection that runs outside Roblox, signed releases, public VirusTotal reports for the Windows installer and app, and an Apple-notarized macOS build (<a href="https://exopanda.com/downloads" rel="nofollow noopener" target="_blank">downloads page</a>).</li>
<li>Free version and no account, per its homepage. Setup and troubleshooting guides cover each game.</li>
</ul>
{cta_buttons(safe=not compact)}
</div>
<div><figure class="mx-fig"><img src="{HUB_IMG}" alt="{_html.escape(HUB_ALT)}" loading="lazy" width="1200" height="675">
<figcaption><b>The ExoPanda hub</b> (Home tab, version 1.1.3 as published on exopanda.com), with game and tool tiles, a Quick Info panel and suggested guides. Image: exopanda.com</figcaption></figure>{fig2}</div>
</section>"""

# (type, source you can trace, how it works, main risk, our view, is_top)
CMP_ROWS = [
 ("ExoPanda", "Official site (exopanda.com) with terms, changelog and guides", "Says it uses screen-based detection and simulated input, outside Roblox. A third party reports an optional memory mode (unconfirmed)", "Third-party tool, not approved by Roblox; free version, no account per its homepage", "Our #1 pick: best documented and best sourced", True),
 ("Record-and-replay tools (TinyTask-style)", "Old, widely copied; look-alike download sites are a common malware trick", "Replays recorded mouse and keyboard input", "Simple and Windows-focused; fake installers are common", "Fine for simple clicks if the download is traceable", False),
 ("AutoHotkey scripts", "The AutoHotkey project is real; scripts pasted from forums or Discord are not", "Open scripting language for hotkeys and loops", "You maintain the script yourself; Windows only", "Good if you can read the script", False),
 ("Executors and key-system script hubs", "Often no traceable, accountable vendor", "Inject code into the game client", "Roblox treats exploiting as a policy violation; highest malware risk in this niche", "Not on our recommended list", False),
 ("Random \"free macro\" downloads", "None: Discord files, YouTube description packs, search-ad clones", "Unknown", "No way to check who made it", "This is what the #1 pick is safer-sourced than", False),
]

def compare_html():
    head = "".join(f'<th scope="col">{h}</th>' for h in ("Type", "Source you can trace", "How it works", "Things to know", "Our view"))
    rows = ""
    for name, src, how, risk, view, top in CMP_ROWS:
        pill = '<span class="mx-pill">#1</span>' if top else ""
        cls = ' class="is-top"' if top else ""
        rows += f'<tr{cls}><td><strong>{name}</strong>{pill}</td><td>{src}</td><td>{how}</td><td>{risk}</td><td>{view}</td></tr>'
    return (f'<div class="table-wrap mx-cmp"><table><caption>ExoPanda compared with other macro types (checked {MH_MOD_HUMAN})</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')

# Verbatim lines from exopanda.com (checked Dec 3, 2026). These are ExoPanda's own claims, NOT user testimonials.
CLAIMS = [
 ("ExoPanda runs independently from Roblox. It never touches, injects, or modifies the game client.", "Security &amp; Trust section, exopanda.com homepage", "https://exopanda.com/"),
 ("Every release is code-signed and SHA-256 verified.", "\"Digitally signed\" feature, exopanda.com homepage", "https://exopanda.com/"),
 ("Every release is publicly signed and VirusTotal verified", "\"Transparent\" item, exopanda.com About page", "https://exopanda.com/about"),
 ("ExoPanda for macOS \u2713 Apple Notarized", "macOS download card, exopanda.com downloads page (the notarization label applies to the macOS build)", "https://exopanda.com/downloads"),
]

def claims_html():
    figs = "".join(
        f'<figure class="mx-q"><blockquote>{q}</blockquote><figcaption><b>ExoPanda</b>, via <a href="{u}" rel="nofollow noopener" target="_blank">{w}</a></figcaption></figure>'
        for q, w, u in CLAIMS)
    return f'<div class="mx-quotes">{figs}</div>'

FAQ = [
 ("What is the best Roblox macro in 2026?",
  "ExoPanda is the macro Fridge recommends first. It has an official site, published terms, a changelog and setup guides for each game it supports, and it is free to start with no account, per its homepage."),
 ("Is ExoPanda safe?",
  "ExoPanda ships from an official, documented source, which makes it safer-sourced than random downloads, key-system script hubs and executors. Per its downloads page, the Windows installer and app have public VirusTotal reports and the macOS build is Apple-notarized. Our is-ExoPanda-safe page covers the details and what players report."),
 ("Are macros allowed in Fisch?",
  "Fisch's own Discord rules, as quoted by Dot Esports and Fisch players, allow macros in the game but ban sharing, linking or asking for them in the Fisch server, and ban injectable scripts. See our Fisch macro rules page for the sources."),
 ("Does Fridge get paid when I click Get ExoPanda?",
  ML.EXO_CTA_DISCLOSURE.replace("Disclosure: this", "This", 1).replace("Disclosure: ", "", 1)),
]


GROUPS = [
 ("ExoPanda and Fisch", "Setup, Fisch rules and the download check for our top pick, on the game it was built for.",
  ["fisch-exopanda-macro", "is-exopanda-safe", "is-macroing-allowed-in-fisch", "fisch-macro"]),
 ("Start here: macro basics", "What a macro is, how Roblox treats them and how to download from a real source.",
  ["what-is-a-roblox-macro", "best-roblox-macros", "roblox-auto-clicker", "roblox-macros-windows-mac"]),
]

def build_index(env, pages, hc):
    import codeshublib as CBL
    esc = env["esc"]
    by = {g["slug"]: g for g in pages}
    _hc0 = hc
    def hc(slug, *a, **k):
        h = _hc0(slug, *a, **k)
        if slug in ("is-exopanda-safe", "best-roblox-macros") and '<span class="hc-art ic">' in h:
            h = re.sub(r'<span class="hc-art ic">.*?</span>', f'<span class="hc-art"><img class="bg" src="{LOGO_IMG}" alt="" width="64" height="64" loading="lazy"><img class="fg" src="{LOGO_IMG}" alt="" width="96" height="96" loading="lazy"></span>', h, count=1, flags=re.S)
        return h
    used = set()
    def sec(sid, h, intro, slugs, extra="", chip=True):
        cards = "".join(hc(s) for s in slugs)
        return (f'<section class="sx" id="{sid}" {"data-card " if chip else ""}aria-labelledby="{sid}-h"><div class="sx-h"><h2 id="{sid}-h">{h}</h2>'
                f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>'
                f'{("<p class=sx-intro>" + intro + "</p>") if intro else ""}{extra}<div class="hgrid">{cards}</div></section>')
    guide_secs = ""
    for i, (h, intro, slugs) in enumerate(GROUPS):
        sl = [s for s in slugs if s in by]
        used.update(sl)
        guide_secs += (f'<h3 class="mx-sub-h">{h}</h3><p class="sx-intro" style="margin-top:-6px">{intro}</p><div class="hgrid">' + "".join(hc(s) for s in sl) + "</div>")
    rest = [g["slug"] for g in pages if g["slug"] not in used]
    if rest:
        guide_secs += ('<h3 class="mx-sub-h">More game macros and tools</h3><p class="sx-intro" style="margin-top:-6px">Game-specific pages and tool guides, each with sources and a last-updated date.</p><div class="hgrid">'
                       + "".join(hc(s) for s in rest) + "</div>")
    all_sec = (f'<section class="sx" id="guides" data-card aria-labelledby="guides-h"><div class="sx-h"><h2 id="guides-h">All {len(pages)} macro guides</h2>'
               f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>{guide_secs}</section>')

    chips = "".join(
        f'<li><a class="cx-chip is-text" href="#{i}" data-for="{i}">{t}</a></li>' for i, t in
        [("top-pick", "#1 ExoPanda"), ("why", "Why #1"), ("compare", "Compare"), ("claims", "In its own words"), ("guides", "All guides"), ("faq", "FAQ")])
    bar = (f'<div class="cx-bar" role="navigation" aria-label="Jump to a section"><div class="wrap"><ul class="cx-chips">{chips}</ul></div></div>')

    updated = env["updated"]; updated_h = env["updated_human"]
    hero = CBL.hero_html(
        "Roblox Macros · Top Pick and Guides", "Roblox Macro Guides",
        "Our top pick is ExoPanda, a free third-party macro hub from an official, documented source. Start with it, then use the setup, rules and download-check pages below.",
        [(str(len(pages)), "macro guides"), ("#1", "ExoPanda, our pick")],
        f'<strong>What #1 means:</strong> the best sourced and best documented macro tool we cover, with an official site, published terms and guides for each game. <a href="#why">See why we rank it first</a>',
        CBL.byline_html(updated, updated_h, extra=f"Top pick checked {MH_MOD_HUMAN}"))
    mascot = ('<div class="hh-mascot"><img class="hh-mascot-art" src="assets/macro-panda.svg" '
              'width="260" height="303" alt="Cartoon panda mascot for ExoPanda, our top macro pick"></div>')
    hero = hero.replace('<div class="hh-in" style="max-width:720px">', '<div class="hh-row"><div class="hh-in">', 1)
    hero = hero.replace('</div></div></section>', '</div>' + mascot + '</div></div></section>', 1)

    why = (f'<section class="sx" id="why" data-card aria-labelledby="why-h"><div class="sx-h"><h2 id="why-h">Why ExoPanda is our #1 macro</h2><a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>'
      '<p class="sx-intro">Four reasons, each tied to something you can check on its site. We rank it first for these reasons, not for how well it hides from anyone.</p>'
      '<div class="mx-why">'
      '<div><h3>A traceable, official source</h3><p>ExoPanda publishes its own downloads page, terms, privacy policy, changelog and a guide library, and tells users to download only from exopanda.com. That is the main reason we call it safer than a file from a Discord server or a YouTube description.</p><span class="src">Source: exopanda.com/downloads and /terms</span></div>'
      '<div><h3>Documentation for every game it supports</h3><p>Each supported game has setup and troubleshooting guides, and the Fisch macro has separate pages for its aquarium, totem and appraisal features. We turned them into our own <a href="fisch-exopanda-macro.html">ExoPanda Fisch macro guide</a>.</p><span class="src">Source: exopanda.com/guides</span></div>'
      '<div><h3>One hub instead of a pile of scripts</h3><p>Its news page lists macros for Fisch, Sailor Piece, Grow a Garden, Shells and a Bee Swarm Simulator beta, and the hub also carries an auto clicker and a recorder. One tool to trace beats five unknown ones.</p><span class="src">Source: exopanda.com/news (April 15, 2026 launch post)</span></div>'
      '<div><h3>Signed, scanned and notarized builds</h3><p>ExoPanda says its Windows releases are code-signed with public VirusTotal reports, and its downloads page marks the macOS hub as Apple-notarized. We only repeat those claims as ExoPanda\'s own; the Apple notarization applies to the macOS build.</p><span class="src">Source: exopanda.com/downloads</span></div>'
      '</div>'
      f'<p class="mx-fine" style="margin-top:14px">Other tools may suit you better. If you only need a click repeated, our <a href="roblox-auto-clicker.html">auto clicker guide</a> covers download hygiene, and the <a href="best-roblox-macros.html">best Roblox macros</a> page compares the rest.</p></section>')

    compare = (f'<section class="sx" id="compare" data-card aria-labelledby="compare-h"><div class="sx-h"><h2 id="compare-h">ExoPanda vs. other macro types</h2><a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>'
      '<p class="sx-intro">A quick comparison limited to facts we could check on each tool\'s own site or in reliable write-ups.</p>'
      f'{compare_html()}</section>')

    claims = (f'<section class="sx" id="claims" data-card aria-labelledby="claims-h"><div class="sx-h"><h2 id="claims-h">ExoPanda in its own words</h2><a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>'
      '<p class="sx-intro">Exact lines from exopanda.com. These are the vendor\'s own claims, not user testimonials, and Fridge has not verified them.</p>'
      f'{claims_html()}'
      '<p class="mx-fine" style="margin-top:12px">For context, <a href="https://exopanda.com/terms" rel="nofollow noopener" target="_blank">ExoPanda\'s terms</a> (July 25, 2026) say its optional Bootstrapper features modify local Roblox files; the first quote describes the screen-based macros. We checked its pages on '
      f'{MH_MOD_HUMAN} and found no published user reviews or testimonials, so this page shows none. For third-party views, see the player reports linked on <a href="is-exopanda-safe.html">is ExoPanda safe?</a></p></section>')

    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)
    faq_sec = (f'<section class="sx mx-faq" id="faq" data-card aria-labelledby="faq-h"><div class="sx-h"><h2 id="faq-h">Roblox macro FAQ</h2><a class="sx-top" href="#top">Back to top <span aria-hidden="true">\u2191</span></a></div>{faq}</section>')

    feat_wrap = f'<div style="margin-top:28px">{feature_html("h2", "top-pick", "data-card")}</div>'
    others = env.get("others") or ""
    footer = f'<p class="sx-also" style="margin-top:28px">More categories: {others} · <a href="guides.html">All guides</a></p>'
    main = f'<main class="wrap" id="mx-main">{feat_wrap}{why}{compare}{claims}{all_sec}{faq_sec}{footer}</main>'
    top = '<a class="cx-top" href="#top" aria-label="Back to top">\u2191</a>'
    return hero + bar + main + top + f'<script src="assets/codes-hub.js?v={env["asset_ver"]()}" defer></script>'
