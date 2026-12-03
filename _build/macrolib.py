"""Shared pieces for Roblox macro guides. Disclaimers stay honest: no undetectable claims, no affiliation."""
TOS = "https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use"
CHEAT = "https://en.help.roblox.com/hc/en-us/articles/203312450-Cheating-and-Exploiting"
EXO = "https://exopanda.com/"
EXO_DL = "https://exopanda.com/downloads"
EXO_TOOLS = "https://exopanda.com/tools"
EXO_GUIDES = "https://exopanda.com/guides"
EXO_TOS = "https://exopanda.com/terms"
EXO_SYS = "https://exopanda.com/guides/how-to-use-the-macro-system"
EXO_GAG = "https://exopanda.com/guides/grow-a-garden-macro"
EXO_FISCH = "https://exopanda.com/guides/fisch"
EXO_BSS = "https://exopanda.com/guides/bee-swarm"
EXO_PS99 = "https://exopanda.com/guides/pet-simulator-99-macro"

# ---- ExoPanda call-to-action (single place to change) ----
# To switch to an affiliate link: set EXO_CTA_URL to the affiliate URL and EXO_CTA_IS_AFFILIATE = True.
# That flips the link rel to "sponsored nofollow noopener" and swaps the on-page disclosure text.
EXO_CTA_URL = "https://exopanda.com/downloads"
EXO_CTA_IS_AFFILIATE = False
EXO_CTA_REL = "sponsored nofollow noopener" if EXO_CTA_IS_AFFILIATE else "nofollow noopener"
EXO_CTA_DISCLOSURE = (
    "Disclosure: this link is an affiliate link. If you download ExoPanda through it, Fridge may earn a commission at no cost to you. It does not change what this page says about ban risk."
    if EXO_CTA_IS_AFFILIATE else
    "Disclosure: this is a plain link to ExoPanda's official downloads page. As of December 3, 2026, Fridge has no affiliate or sponsorship deal with ExoPanda and earns nothing if you click it."
)
def exo_cta(label="Get ExoPanda (official site)"):
    return (f'<p class="exo-cta"><a class="btn" href="{EXO_CTA_URL}" rel="{EXO_CTA_REL}" target="_blank">{label}</a> '
            f'<a class="btn ghost" href="#risk">Read the ban risk first</a></p>'
            f'<p class="small">{EXO_CTA_DISCLOSURE}</p>')

DISCLAIMER = f'''<div class="callout warn"><strong>Roblox Terms of Use and ban risk:</strong> Using a macro, auto clicker, record-and-replay tool or bot to play Roblox for you can break the <a href="{TOS}" rel="noopener" target="_blank">Roblox Terms of Use</a> and a game's own rules. Roblox's <a href="{CHEAT}" rel="noopener" target="_blank">Cheating and Exploiting</a> policy says exploiting or cheating can lead to account deletion, and unofficial programs are a common way to steal passwords. Marketing that says a tool is "external," "no injection," "undetectable" or "safe" does not make it allowed, and Fridge cannot verify any safety or ban-risk claim. You can be kicked, banned from a game or actioned on your account. Use third-party software at your own risk. Fridge is not affiliated with Roblox Corporation or with any macro vendor.</div>'''

MALWARE = '''<div class="callout warn"><strong>Malware warning:</strong> A large share of "free Roblox macro" and "auto clicker" downloads on random websites, Discord servers and YouTube descriptions are malware or password stealers. Only install software you can trace to a real official site, scan the file, and never type your Roblox password into a macro tool. If a download asks you to turn off antivirus, run an executor or paste a script into Roblox, close it.</div>'''

CORE_SOURCES = [
    ("Roblox Terms of Use", TOS),
    ("Roblox Support: Cheating and Exploiting", CHEAT),
    ("ExoPanda homepage (third-party macro hub; not affiliated with Fridge)", EXO),
    ("ExoPanda Terms of Service", EXO_TOS),
]

def make(slug, kw, title, h1, desc, kw2, related, lead, sections, faq, sources=(), howto=None, heading=None, extra_body="",
         videos=None, cover=None, image_alt=None, date="2026-11-12", game="Roblox", chapters=None):
    secs = "\n".join(f'<h2 id="{a}">{h}</h2>\n{b}' for a,h,b in sections)
    more = ('<h2 id="more">More Roblox Macro Guides</h2>\n<p>Start with <a href="what-is-a-roblox-macro.html">what a Roblox macro is and whether it can get you banned</a>, '
            'the <a href="best-roblox-macros.html">best Roblox macros and auto clickers</a> overview, or the full list on our <a href="tag-macro.html">Roblox Macros</a> hub. '
            'Fisch players should read <a href="is-macroing-allowed-in-fisch.html">is macroing allowed in Fisch?</a>, and anyone looking at ExoPanda should read <a href="is-exopanda-safe.html">is ExoPanda safe?</a> first. '
            'For idle play that does not automate your inputs, see <a href="how-to-afk-in-roblox.html">how to AFK in Roblox</a>.</p>')
    video_slot = "{VIDEO0}" if videos else "{VIDEO_PLACEHOLDER}"
    body = f'<p class="lead">{lead}</p>\n{{CHAPTERS}}\n{video_slot}\n{DISCLAIMER}\n{MALWARE}\n{secs}\n{extra_body}{more}\n'
    src = list(CORE_SOURCES) + list(sources)
    g = dict(slug=slug, title=title, h1=h1, desc=desc, cat="Macro", game=game, date=date, videos=list(videos or []),
                kw_primary=kw, kw_secondary=kw2, related=related, chapters=chapters, howto=howto, sources=src, body=body, faq=faq)
    if cover:
        g["cover"] = cover
    if image_alt:
        g["image_alt"] = image_alt
    return g
