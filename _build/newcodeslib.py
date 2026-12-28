"""Builder for the December 2026 batch of codes pages (h01+).

Each page passes data that was checked by hand against 2+ independent sources. This only lays out the standard sections
(lead, official icon with credit, active table, how to redeem, disputed, single-source codes left out, expired, fixes,
safety, FAQ). The prose, tips and fixes are written per game in the g/h*.py modules, so the pages are not templates of each other.
Codes first parse into the codes hub from the first <table> under id="active" and the <code> tags under id="expired"."""
import html, re


def _esc(s):
    return html.escape(s, quote=True)


def _table(caption, head, rows, plain=False):
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><caption>{caption}</caption><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def make(*, slug, game, short, dev, icon_slug, title, h1, desc, kw, kw2, related, sources, howto, active, lead, intro,
         expired, redeem_note, fix, tips, faq, redeem_steps_html, disputed=(), disputed_note="", unverified="", best="",
         more="", checked="2026-12-04", checked_human="December 4, 2026", month="December 2026", cols=("Code", "Reward", "Listed active by"),
         empty_row=None, active_note="", extra_after_active="", expired_note="", expired_intro="", published=""):
    n = len(active)
    if n:
        rows = [(f'<code class="code-on">{c}</code>', r, s) for c, r, s in active]
        act_html = _table(f"Active codes confirmed by at least two sources, last checked {checked_human}", cols, rows)
    else:
        act_html = _table(f"Active codes, last checked {checked_human}", cols, [(f'<em>{empty_row}</em>', "", "")])
    icon = (f'<figure style="display:flex;align-items:center;gap:14px;margin:18px 0"><img src="assets/game-icons/{icon_slug}.webp" '
            f'alt="{_esc(game)} official Roblox game icon" width="96" height="96" loading="lazy" decoding="async" style="border-radius:18px;flex:none">'
            f'<figcaption class="small">Game icon &copy; {_esc(dev)}, from Roblox. Not affiliated with Roblox or {_esc(dev)}.</figcaption></figure>')
    dis = ""
    if disputed:
        dis = (f'<h2 id="disputed">{short} Codes With Conflicting Reports</h2>' + (f"<p>{disputed_note}</p>" if disputed_note else "") +
               _table("Disputed codes, not counted as working", ["Code", "Listed reward", "Why it's disputed"], [(f'<code class="code-maybe">{c}</code>', r, w) for c, r, w in disputed]) +
               f"<p>Testing disputed {short} codes costs nothing—paste each one in-game and move on if it returns invalid or expired.</p>")
    unv = f'<h2 id="unverified">Single-Source Codes We Left Out</h2><p>{unverified}</p>' if unverified else ""
    exp_codes = ", ".join(f'<code class="code-off">{c}</code>' for c in expired)
    if expired:
        exp_block = f'{expired_intro or "<p>These no longer work, according to at least two of the sources we checked:"} {exp_codes}.{expired_note or " If a code says invalid or expired, it is gone for good."}</p>'
    else:
        exp_block = f"<p>{expired_note}</p>"
    body = f"""
<p class="lead">{lead}</p>
{icon}
{intro}

<h2 id="active">{short} Codes That Work Right Now ({month})</h2>
{act_html}
<p class="small">How we check: a code goes in this table only when at least two independent, dated sources list it as active and none of the in-game checkers we read marks it expired. {active_note}Copy codes exactly, including capitals and numbers.</p>
{extra_after_active}
{best}
<h2 id="redeem">How to Redeem Codes in {short}</h2>
<ol class="steps">{redeem_steps_html}</ol>
{redeem_note}

{dis}
{unv}
<h2 id="expired">Expired Codes</h2>
{exp_block}

<h2 id="fix">Code Not Working? Quick Fixes</h2>
<ul>{''.join(f'<li>{x}</li>' for x in fix)}</ul>

<h2 id="tips">Tips for Your Free Rewards</h2>
<ul>{''.join(f'<li>{x}</li>' for x in tips)}</ul>

<h2 id="safety">Code Safety Warnings</h2>
<div class="callout warn"><strong>Stay safe:</strong> real {short} codes are only typed into the game itself. Never use a code generator, never enter your Roblox password on a site that promises free items, and never download scripts or "auto-redeem" tools. No game code gives Robux. If a site asks you to log in, close it.</div>

<h2 id="more">More Roblox Codes</h2>
<p>{more} Every game we track is listed in our <a href="roblox-codes-november-2026.html">full Roblox codes list for {month}</a>.</p>
"""
    return dict(slug=slug, ld_type=["Article", "BlogPosting"], title=title, h1=h1, desc=desc, cat="Codes", game=game,
                date=published or checked, modified=checked, videos=[], code_count=n, kw_primary=kw, kw_secondary=kw2, related=related, sources=sources,
                howto=howto, body=body, faq=faq)
