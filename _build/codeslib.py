"""Shared builder for codes pages (c21+). Each g/c2x file passes verified data; this renders the standard sections."""
def _tbl(cap, head, rows):
    h="".join(f'<th scope="col">{x}</th>' for x in head)
    r="".join("<tr>"+"".join(f"<td>{c}</td>" for c in row)+"</tr>" for row in rows)
    return f'<div class="table-wrap"><table><caption>{cap}</caption><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'

def make(slug, game, short, kw, title, h1, desc, kw2, related, place_url, universe, rd_slug, extra_sources,
         players, rank_note, active, disputed, expired, redeem, req, expiry, about, tips, newcodes, links_html, faq_extra=(), checked="2026-12-03", chk_human="December 3, 2026", month="December 2026", pub="2026-11-11", custom=None, modified_tz=None, disputed_intro=None, disputed_note=None, faq_override=None):
    n=len(active)
    act_rows=[(f'<code class="code-on">{c}</code>', r, v) for c,r,v in active]
    dis_rows=[(f'<code class="code-maybe">{c}</code>', r, w) for c,r,w in disputed]
    sources=[(f"{game} on Roblox (official game page)", place_url)]+list(extra_sources)+[
        (f"Roblox Den: {game} codes", f"https://robloxden.com/game-codes/{rd_slug}")]
    newest = active[0][0] if active else ""
    import hashlib as _hl
    _v = int(_hl.md5(slug.encode()).hexdigest(), 16) % 5
    _refresh = [
        f"We re-verify {short} codes whenever a patch or milestone hits, comparing the official Roblox page with live trackers.",
        f"Bookmark this {short} tracker—each update triggers a fresh pass across independent code lists and developer posts.",
        f"Our {short} list is audited after game updates so expired entries move out quickly and new drops show up fast.",
        f"Check back after {short} patches: we cross-check active codes against multiple dated trackers before listing them.",
        f"Every {short} code refresh compares the developer's announcements against live community trackers to drop dead entries.",
    ][_v]
    _verify_note = [
        f"Every active {short} entry above passed our <a href=\"editorial-policy.html\">two-source check</a>; enter capitals and symbols exactly as shown.",
        f"Active {short} codes are confirmed across at least two dated sources (see our <a href=\"editorial-policy.html\">editorial policy</a>) and are case-sensitive.",
        f"Only {short} codes backed by two independent trackers or an official post appear here—paste them with exact capitalization.",
        f"Each {short} reward code above was verified on {chk_human}; match uppercase letters, numbers, and punctuation when redeeming.",
        f"We require two-source confirmation for {short} codes (<a href=\"editorial-policy.html\">how we check</a>); copy-paste directly to avoid typos.",
    ][_v]
    _no_dis = f"<p>No disputed entries for {short} as of {chk_human}: every code checked is either confirmed active or clearly expired.</p>"
    _dis_note_def = f"<p>Trying disputed {short} entries takes a few seconds, though any of them may already be disabled.</p>"
    _fixes = [
        f"<li><strong>Match exact casing.</strong> Copy {short} codes directly and trim any trailing space.</li><li><strong>Meet unlock gates.</strong> {req or f'Some {short} rewards require a minimum rank, group join, or playtime.'}</li><li><strong>Switch servers.</strong> Fresh {short} codes sometimes only activate on newly launched game servers.</li><li><strong>Single-use limit.</strong> Each {short} account can claim a given code once.</li><li><strong>Expired entry.</strong> If it still fails, compare it against the {short} expired section above.</li>",
        f"<li><strong>Avoid manual typos.</strong> Paste the {short} string straight into the redeem box with no extra spaces.</li><li><strong>Verify prerequisites.</strong> {req or f'Check whether {short} requires a starter milestone or group membership first.'}</li><li><strong>Hop to a newer lobby.</strong> Older {short} servers occasionally reject brand-new patch codes.</li><li><strong>One claim per player.</strong> Already-redeemed {short} codes return an error on repeat tries.</li><li><strong>Retired code.</strong> Developers disable {short} codes without notice—check the expired list above.</li>",
        f"<li><strong>Watch capitalization.</strong> {short} redemption boxes treat uppercase and lowercase letters differently.</li><li><strong>Check account conditions.</strong> {req or f'Certain {short} codes lock behind playtime, level, or community steps.'}</li><li><strong>Rejoin after updates.</strong> Loading into a fresh {short} server ensures the latest code table is active.</li><li><strong>Already claimed.</strong> Every working {short} code redeems once per Roblox profile.</li><li><strong>No longer valid.</strong> When a {short} code stops working, we move it to the expired archive.</li>",
        f"<li><strong>Paste cleanly.</strong> Typing {short} codes by hand often swaps O/0 or adds a space at the end.</li><li><strong>Confirm requirements.</strong> {req or f'Verify any {short} level, tutorial, or group prerequisite before retrying.'}</li><li><strong>Try a fresh server.</strong> Right after a {short} update, older lobbies may not recognize new codes yet.</li><li><strong>One redemption each.</strong> Repeating a {short} code you claimed earlier will always fail.</li><li><strong>Code retired.</strong> If none of the above fixes it, the {short} code has likely expired.</li>",
        f"<li><strong>Double-check characters.</strong> {short} codes are case-sensitive and fail if a stray space sneaks in.</li><li><strong>Check eligibility.</strong> {req or f'Look for any {short} playtime, level, or group requirement tied to the drop.'}</li><li><strong>Join a new instance.</strong> Switching to a fresh {short} server fixes update-day redemption errors.</li><li><strong>Used previously.</strong> Each {short} code only pays out once per Roblox account.</li><li><strong>Expired drop.</strong> Check the {short} expired list above if the error persists.</li>",
    ][_v]
    _safety = [
        f'<strong>Stay safe:</strong> legitimate {short} codes are only entered inside Roblox. Never trust external code generators, login prompts, or "auto-redeem" downloads—no {short} code awards Robux.',
        f'<strong>Account safety:</strong> redeem {short} codes strictly inside the game client. Skip any website asking for your Roblox password, offering code generators, or promising free Robux.',
        f'<strong>Scam warning:</strong> real {short} promo codes never require leaving Roblox or installing scripts. Close and report any page asking for account credentials in exchange for {short} rewards.',
        f'<strong>Keep your account secure:</strong> only type {short} codes into the official in-game menu. Avoid third-party generators, browser extensions, and sites claiming {short} codes grant Robux.',
        f'<strong>Avoid fake code tools:</strong> genuine {short} codes come from the developer and work inside the game alone—never enter your Roblox login on external reward sites.',
    ][_v]
    _why_fail = [
        f"A {short} code usually fails because it expired, has a capitalization or spacing typo, was already claimed on your account, or needs an unmet prerequisite.",
        f"Most rejected {short} codes are either retired, mistyped (case-sensitive), already redeemed once, or blocked by an in-game requirement.",
        f"If a {short} code returns invalid, check for stray spaces or wrong capitals, confirm you have not used it before, and verify any {short} unlock requirement.",
        f"Common reasons a {short} code stops working include silent developer expiry, case-sensitive typos, prior redemption on the same Roblox account, or older servers.",
        f"Rejected {short} codes are typically expired, copied with an extra space, already claimed on your profile, or locked behind a {short} progression requirement.",
    ][_v]
    body=f"""
<p class="lead">Here are the working <strong>{kw}</strong> for {month}, <strong>last checked <time datetime="{checked}">{chk_human}</time></strong>. There {'is' if n==1 else 'are'} <strong>{n} working code{'s' if n!=1 else ''}</strong> right now, each confirmed by at least two dated sources. {rank_note}</p>
<p class="small"><strong>Update schedule:</strong> {_refresh}</p>
{{CHAPTERS}}
{{VIDEO_PLACEHOLDER}}

<h2 id="active">All Working {short} Codes ({month})</h2>
{(_tbl)(f"Working {short} codes – last checked {chk_human}", ["Code","Reward","Confirmed by"], act_rows)}
<p class="small">{_verify_note}</p>

<h2 id="expiry">{short} Code Expiry Notes</h2>
<ul>{''.join(f'<li>{x}</li>' for x in expiry)}</ul>

<h2 id="redeem">How to Redeem {short} Codes</h2>
<ol class="steps">{''.join(f'<li>{x}</li>' for x in redeem)}</ol>
{f'<div class="callout"><strong>Requirement:</strong> {req}</div>' if req else ''}

<h2 id="disputed">{short} Codes That May Not Work</h2>
{disputed_intro or (_tbl(f"Disputed {short} codes", ["Code","Listed reward","Why it's disputed"], dis_rows) if dis_rows else _no_dis)}
{disputed_note or _dis_note_def}

<h2 id="expired">Expired {short} Codes</h2>
<p>These {short} codes no longer work according to Roblox Den and the other trackers checked on {chk_human}: {', '.join(f'<code class="code-off">{c}</code>' for c in expired)}. Expired entries cannot be redeemed again.</p>

<h2 id="fix">Code Not Working? Quick Fixes</h2>
<ul>{_fixes}</ul>

<h2 id="safety">{short} Code Safety Warnings</h2>
<div class="callout warn">{_safety}</div>

<h2 id="about">About {game}</h2>
{about}

<h2 id="tips">Tips for Using Your Free Rewards</h2>
<ul>{''.join(f'<li>{x}</li>' for x in tips)}</ul>

<h2 id="new">Where to Find New {short} Codes</h2>
<p>{newcodes}</p>
<p>{links_html} Browse every tracked game in our <a href="roblox-codes-november-2026.html">Roblox codes hub ({month})</a>.</p>
"""
    if custom:
        body = _apply_custom(body, custom)
    body=_tune(body, kw, short, faq_extra)
    faq=[(f"How many {short} codes are working?", f"As of {chk_human}, {short} has {n} confirmed working code{'s' if n!=1 else ''}" + (f", led by {newest}." if newest else ".")),
         (f"What is the newest {short} code?", f"{newest} is the latest confirmed working code for {short}." if newest else f"{short} has no confirmed working code right now."),
         (f"How do you redeem {short} codes?", " ".join(re.sub('<[^>]+>','',x) for x in redeem[:4])),
         (f"Why is my {short} code not working?", _why_fail)]+list(faq_extra)
    chapters=[("0:00",f"Intro: free {short} rewards","active"),("0:15",f"All {n} working codes","active"),("0:45","When codes expire","expiry"),("1:00","How to redeem","redeem"),("1:25","Disputed codes","disputed"),("1:45","Safety warnings","safety")]
    howto=(f"How to redeem {short} codes", [(f"Step {i+1}", re.sub('<[^>]+>','',x), "redeem") for i,x in enumerate(redeem)])
    if faq_override:
        faq = faq_override(faq)
    _d = dict(slug=slug, title=title, h1=h1, desc=desc, cat="Codes", game=game, date=pub, modified=checked, videos=[],
        kw_primary=kw, kw_secondary=kw2, related=related, chapters=chapters, howto=howto, sources=sources, body=body, faq=faq,
        code_count=n)
    if modified_tz:
        _d["modified_tz"] = modified_tz
    return _d
import re

def _plain(t): return re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",re.sub(r"<!--.*?-->"," ",t,flags=re.S)))
def _tune(body, kw, short, faq_extra):
    words=len(re.findall(r"[\w'+.&-]+", _plain(body)))+190
    kwn=len(kw.split()); target=max(3, round(0.015*words/kwn))
    low=_plain(body).lower(); occ=low.count(kw.lower())+2  # ~2 in the generated FAQ
    pat=re.compile(re.escape(short)+r" (Codes|codes)")
    ms=list(pat.finditer(body))
    if kw.lower()!=(short+" codes").lower() and occ<target:
        # promote some "{short} codes" to the full keyword
        need=target-occ; out=[]; last=0; done=0
        for m in ms:
            if done>=need: break
            if "<h2" in body[max(0,m.start()-40):m.start()] and done==0: pass
            title = kw.title() if m.group(1)=="Codes" else kw[:1].upper()+kw[1:] if body[m.start()-2:m.start()] in (". ","> ") else kw
            out.append(body[last:m.start()]); out.append(title if m.group(1)=="Codes" else kw if not body[m.start()-2:m.start()] in (". ","> ") else kw[:1].upper()+kw[1:]); last=m.end(); done+=1
        out.append(body[last:]); return "".join(out)
    if occ>target and kw.lower()==(short+" codes").lower():
        extra=occ-target; keep=len(ms)-extra
        out=[]; last=0
        for i,m in enumerate(ms):
            if i<keep: continue
            out.append(body[last:m.start()]); out.append(m.group(1)); last=m.end()
        out.append(body[last:]); return "".join(out)
    return body

def _apply_custom(body, custom):
    """Replace whole <h2 id=...> sections (heading + content until next h2), or the lead, with page-specific prose."""
    for key, html_ in custom.items():
        if key == "lead":
            body = re.sub(r'<p class="lead">.*?</p>\s*(<p class="small"><strong>Refreshed regularly:</strong>.*?</p>)?', lambda m: html_, body, count=1, flags=re.S)
            continue
        pat = re.compile(r'<h2 id="' + re.escape(key) + r'">.*?(?=<h2 |\Z)', re.S)
        assert pat.search(body), key
        body = pat.sub(lambda m: html_.strip() + "\n\n", body, count=1)
    return body
