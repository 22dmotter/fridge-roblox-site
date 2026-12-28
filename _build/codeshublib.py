"""Codes hub (roblox-codes-november-2026.html) layout and the small bits shared with tag-codes.html.

Everything on the hub is read from the codes pages themselves at build time (the first table under
each page's "active" heading, and the codes named in its expired section), so the hub can never list a
code that its game page does not. build.py calls build_hub(env) once the game catalog exists."""
import re, html as _html

# --- wording knobs -------------------------------------------------------------------------------
# Recheck cadence. Leave as None until a real recurring recheck exists; the page then says "rechecked
# regularly". Set e.g. "every week" and every sentence below switches to "rechecked every week".
CODES_RECHECK_CADENCE = None

def recheck_phrase():
    return f"rechecked {CODES_RECHECK_CADENCE}" if CODES_RECHECK_CADENCE else "rechecked regularly"

HUB_SLUG = "roblox-codes-november-2026"      # slug kept so the live URL does not change
PROMO_SLUG = "roblox-promo-codes"             # Roblox's own promo codes: shown as the promo box, not as a "game"
FEATURED_MAX_SHOWN = 4                        # codes shown per game before "Show all" (a game with one more than this shows them all)
EXPIRED_MAX_SHOWN = 10

CSS = r"""
/* ===== Codes hub (body.cxp) and the codes index filter ===== */
html{scroll-behavior:smooth}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
body.cxp .hh{padding:34px 0 30px}
body.cxp .hh .crumbs{margin:0 0 18px}
body.cxp .hh h1{font-size:clamp(1.8rem,5.4vw,2.7rem)}
.cx-stats{display:grid;grid-template-columns:repeat(2,max-content);gap:10px;list-style:none;margin:0 0 18px;padding:0}
.cx-stats li{background:rgba(10,15,20,.65);border:1px solid var(--hl2);border-radius:10px;padding:8px 14px;font-size:.84rem;color:var(--mut);line-height:1.25}
.cx-stats b{display:block;font-size:1.25rem;color:#fff;font-weight:600;letter-spacing:-.01em}
.cx-note{margin:0 0 18px;max-width:64ch;font-size:.95rem;color:#cbd8e3;border-left:3px solid var(--acc);padding:2px 0 2px 14px}
.cx-note a{color:#fff;font-weight:600}
/* sticky jump bar */
.cx-bar{position:sticky;top:calc(var(--hh,60px) - var(--cxs,0px));z-index:4;background:rgba(10,15,20,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--hl)}
.cx-bar .wrap{padding-top:0;padding-bottom:0}
.cx-find{display:flex;align-items:center;gap:10px;height:var(--cxs,0px);overflow:hidden}
.cx-find label{position:absolute;left:-999px}
.cx-find input{flex:1;min-width:0;height:40px;background:var(--bg2);border:1px solid var(--hl2);color:var(--txt);border-radius:10px;padding:0 14px;font:inherit;font-size:.95rem}
.cx-find input::placeholder{color:#8ea3b5}
.cx-find input:focus{outline:2px solid var(--acc);border-color:transparent}
.cx-count{font-size:.8rem;color:var(--mut);white-space:nowrap}
.cx-chips{display:flex;gap:8px;list-style:none;margin:0;padding:8px 0 10px;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x proximity;scrollbar-width:none;-webkit-overflow-scrolling:touch;mask-image:linear-gradient(90deg,transparent 0,#000 14px,#000 calc(100% - 28px),transparent 100%)}
.cx-chips::-webkit-scrollbar{display:none}
.cx-chips li{flex:none;scroll-snap-align:start}
.cx-chips li.cx-sep{width:1px;background:var(--hl2);margin:4px 2px}
.cx-chips li.cx-grp{align-self:center;padding:0 2px 0 10px;margin-left:2px;border-left:1px solid var(--hl2);font-size:.68rem;font-weight:600;letter-spacing:0;color:var(--mut);white-space:nowrap}
.cx-chips li.cx-grp:first-child{border-left:0;padding-left:2px;margin-left:0}
.cx-chip.is-promo{border-color:rgba(74,222,128,.4)}.cx-chip.is-promo small{color:var(--ok)}
.cx-chip{display:inline-flex;align-items:center;gap:7px;height:34px;padding:0 12px 0 6px;background:var(--bg2);border:1px solid var(--hl);border-radius:999px;color:#cbd8e3;font-size:.84rem;font-weight:600;text-decoration:none;white-space:nowrap}
.cx-chip:hover,.cx-chip:focus-visible{color:#fff;border-color:var(--hl2);background:#16212c}
.cx-chip[aria-current=true]{color:#fff;border-color:var(--acc);box-shadow:inset 0 -2px 0 var(--acc)}
.cx-chip small{color:var(--mut);font-weight:600;font-size:.74rem}
.cx-chip .ic{width:22px;height:22px;border-radius:7px;flex:none}
.cx-chip.is-text{padding:0 14px}
.cx-ic{display:inline-flex;align-items:center;justify-content:center;border-radius:10px;overflow:hidden;flex:none;background:var(--ph,var(--acc));color:var(--ink);font-weight:600;letter-spacing:.03em}
.cx-ic img{width:100%;height:100%;object-fit:cover;display:block}
.cx-ic.s{width:22px;height:22px;font-size:.58rem;border-radius:7px}
.cx-ic.m{width:46px;height:46px;font-size:.9rem;border-radius:12px;box-shadow:var(--sh)}
.cx-ic.r{width:34px;height:34px;font-size:.72rem;border-radius:9px}
[hidden]{display:none!important}
/* sections reuse .sx / .sx-h from the homepage */
body.cxp main .sx{scroll-margin-top:calc(var(--hh,60px) + var(--bh,100px) + 12px)}
.sx-top{font-size:.84rem;font-weight:600;color:var(--mut);text-decoration:none;white-space:nowrap}
.sx-top:hover{color:#fff}.sx-top span{color:var(--acc)}
/* game cards */
/* Game cards: full-width cards stacked one above the other, in DOM order (alphabetical in A to Z). Each card's codes
   are laid out in two columns inside it on desktop (see .cg-list below), so a card is only as tall as its own content
   and nothing sits beside it: no holes, and the order is top to bottom. */
.cg-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;align-items:stretch}
.cg{scroll-margin-top:calc(var(--hh,60px) + var(--bh,100px) + 12px);background:var(--card);border:1px solid var(--hl);border-radius:14px;box-shadow:var(--sh);padding:14px 16px 12px;display:flex;flex-direction:column;min-width:0}
.cg:target{border-color:rgba(255,176,32,.55)}
.cg-h{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.cg-h>div{min-width:0;flex:1}
.cg h3{margin:0;font-size:1.05rem;line-height:1.25;font-weight:600}
.cg h3 a{color:var(--txt);text-decoration:none}.cg h3 a:hover{color:#fff;text-decoration:underline}
.cg-m{margin:2px 0 0;font-size:.8rem;color:var(--mut)}
.cg-m .ok{color:var(--ok);font-weight:600}
.cg-list{list-style:none;margin:0;padding:0;display:block}
.cg-code{display:grid;grid-template-columns:minmax(8.6rem,max-content) minmax(0,1fr);align-items:center;gap:4px 14px;padding:8px 0;border-top:1px solid var(--hl)}
.cg-code .rw{font-size:.86rem;color:#b3c4d2;line-height:1.35;min-width:0;overflow-wrap:anywhere}
.cx-pill{font-size:.68rem;font-weight:600;letter-spacing:0;border-radius:999px;padding:3px 8px;white-space:nowrap}
.cx-pill.ok{color:var(--ok);background:rgba(74,222,128,.12)}
.cx-pill.old{color:var(--bad);background:rgba(248,113,113,.12)}.cx-pill.maybe{color:var(--warn);background:rgba(251,191,36,.12)}
.cx-code{display:inline-flex;align-items:center;gap:8px;max-width:100%;background:#0b1118;border:1px solid rgba(74,222,128,.35);border-radius:8px;padding:0 0 0 10px;color:var(--ok);font:inherit}
.cx-code code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.88rem;font-weight:600;color:var(--ok);background:none;padding:6px 0;overflow-wrap:anywhere;user-select:all}
.cx-copy{border:0;border-left:1px solid var(--hl2);background:transparent;color:var(--mut);font:inherit;font-size:.74rem;font-weight:600;padding:0 10px;align-self:stretch;cursor:pointer;border-radius:0 8px 8px 0}
.cx-copy:hover,.cx-copy:focus-visible{color:var(--ink);background:var(--acc)}
.cx-copy.done{color:var(--ink);background:var(--ok)}
.cx-copy[hidden]{display:none}
.cx-code.is-old{border-style:dashed;border-color:rgba(248,113,113,.4);padding-right:10px;color:var(--bad)}.cx-code.is-old code{color:var(--bad);text-decoration:line-through;text-decoration-color:rgba(248,113,113,.7);user-select:text}
.cx-code.is-maybe{border-color:rgba(251,191,36,.45)}.cx-code.is-maybe code{color:var(--warn)}
/* "On this page" section navigation under the hero */
.cx-toc{padding:18px 0 0}
.cx-toc-box{border:1px solid var(--hl);border-radius:14px;background:var(--card);padding:14px 16px 12px;display:grid;gap:12px}
.cx-toc-k{margin:0;font-size:.72rem;font-weight:600;letter-spacing:0;color:var(--mut)}
.cx-toc-row{display:grid;gap:8px}
.cx-toc-row>span{font-size:.8rem;font-weight:600;color:#e6eef5}
.cx-toc ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.cx-toc a{display:inline-flex;align-items:center;gap:7px;min-height:34px;padding:0 13px;background:var(--bg2);border:1px solid var(--hl);border-radius:999px;color:#cbd8e3;font-size:.84rem;font-weight:600;text-decoration:none}
.cx-toc a:hover,.cx-toc a:focus-visible{color:#fff;border-color:var(--hl2);background:#16212c}
.cx-toc a small{color:var(--mut);font-weight:600;font-size:.74rem}
.cx-toc a.is-promo{border-color:rgba(74,222,128,.4)}.cx-toc a.is-promo small{color:var(--ok)}
@media(min-width:820px){.cx-toc-row{grid-template-columns:130px 1fr;align-items:center}}
/* featured platform promo box at the top of the codes hub */
.cx-feat{padding:18px 0 4px;scroll-margin-top:calc(var(--hh,60px) + 12px)}
/* alphabetical stand-in for a game that is already shown in Trending now */
.cg.cg-ref{padding:8px 16px;border-style:dashed;box-shadow:none;flex-direction:row;align-items:center;gap:12px}
.cg-ref h3{font-size:1rem}
.cg-ref .cg-m{margin:0 0 0 auto;white-space:nowrap}
.cg-ref .cg-h{margin:0}
.cg-ref .cg-m a{color:var(--acc);text-decoration:none;font-weight:600}.cg-ref .cg-m a:hover{text-decoration:underline}
.cx-sub{color:var(--mut);font-weight:600}
.cx-feat-box{display:grid;gap:16px;border:1px solid rgba(255,176,32,.5);border-radius:18px;padding:20px;background:rgba(255,255,255,.03);box-shadow:var(--sh)}
.cx-feat-k{margin:0 0 6px;font-size:.74rem;font-weight:600;letter-spacing:0;color:var(--acc)}
.cx-feat h2{margin:0 0 8px;font-size:1.35rem;line-height:1.2;font-weight:600;letter-spacing:-.015em}
.cx-feat p{margin:0;color:#cbd8e3;font-size:.94rem}
.cx-feat-code{display:flex;flex-wrap:wrap;align-items:center;gap:10px 12px;padding:14px;border-radius:14px;background:rgba(10,15,20,.55);border:1px solid var(--hl2)}
.cx-feat-code .rw{flex:1;min-width:180px;color:#e6eef5;font-size:.92rem}
.cx-feat-more{display:inline-block;margin-top:12px;font-weight:600;color:var(--acc);text-decoration:none}
.cx-feat-more:hover{text-decoration:underline}
@media(min-width:820px){.cx-feat-box{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);align-items:center;padding:24px 26px}.cx-feat h2{font-size:1.5rem}}
.cg details{margin-top:10px}
.cg summary{cursor:pointer;font-size:.84rem;font-weight:600;color:#cbd8e3;list-style:none;padding:4px 0}
.cg summary::-webkit-details-marker{display:none}
.cg summary:before{content:"+ ";color:var(--acc)}.cg details[open]>summary:before{content:"– "}
.cg summary:hover{color:#fff}
.cg details .cg-list{margin-top:8px}
.cg-exp-list{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 0;padding:0;list-style:none}
.cg-exp-list li{display:block}
.cg-exp-note{margin:8px 0 0;font-size:.8rem;color:var(--mut)}
.cg-f{margin-top:auto;padding-top:12px;font-size:.86rem}
.cg-f a{font-weight:600;color:#e6eef5;text-decoration:none;border-bottom:1px solid var(--hl2)}.cg-f a:hover{color:var(--acc);border-color:var(--acc)}
/* games with no working codes */
.cx-none{list-style:none;margin:0;padding:0;display:grid;gap:10px;grid-template-columns:1fr}
.cx-none li{display:flex;align-items:center;gap:12px;background:var(--card);border:1px solid var(--hl);border-radius:12px;padding:10px 12px;min-width:0}
.cx-none a{font-weight:600;color:var(--txt);text-decoration:none}.cx-none a:hover{color:#fff;text-decoration:underline}
.cx-none small{display:block;color:var(--mut);font-size:.8rem;margin-top:1px}
.cx-empty{display:none;margin:24px 0;padding:18px;border:1px dashed var(--hl2);border-radius:12px;color:var(--mut);text-align:center}
.cx-empty.show{display:block}
/* promo + method */
.cx-promo{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px;background:var(--card);border:1px solid var(--hl);border-radius:14px;box-shadow:var(--sh);padding:16px 18px}
.cx-promo p{margin:0;flex:1;min-width:230px;color:#b3c4d2;font-size:.92rem}
.cx-how{display:grid;gap:14px;grid-template-columns:1fr;margin:0;padding:0;list-style:none;counter-reset:how}
.cx-how li{counter-increment:how;position:relative;background:var(--card);border:1px solid var(--hl);border-radius:14px;padding:16px 16px 14px 56px;box-shadow:var(--sh)}
.cx-how li:before{content:counter(how);position:absolute;left:16px;top:16px;width:28px;height:28px;border-radius:50%;background:rgba(255,176,32,.14);color:var(--acc);font-weight:600;text-align:center;line-height:28px;font-size:.88rem}
.cx-how h3{margin:0 0 4px;font-size:1rem}
.cx-how p{margin:0;color:#b3c4d2;font-size:.92rem;line-height:1.55}
.cx-prose{max-width:74ch}.cx-prose p,.cx-prose li{color:#cfe0ec}
.cx-prose ol.steps{counter-reset:s;list-style:none;padding:0}.cx-prose ol.steps>li{counter-increment:s;position:relative;padding:10px 12px 10px 50px;margin:8px 0;background:var(--bg2);border:1px solid var(--hl);border-radius:10px}
.cx-prose ol.steps>li:before{content:counter(s);position:absolute;left:12px;top:10px;width:26px;height:26px;border-radius:50%;background:rgba(255,176,32,.14);color:var(--acc);font-weight:600;text-align:center;line-height:26px;font-size:.85rem}
body.cxp .faq details{border-color:var(--hl);background:var(--card)}
.cx-top{position:fixed;right:14px;bottom:16px;z-index:6;width:44px;height:44px;border-radius:50%;border:1px solid var(--hl2);background:rgba(19,29,40,.95);color:#fff;font-size:1.1rem;cursor:pointer;display:none;align-items:center;justify-content:center;box-shadow:var(--sh);text-decoration:none}
.cx-top.show{display:inline-flex}.cx-top:hover{background:var(--acc);color:var(--ink)}
/* codes index (tag-codes) */
.cx-index-cta{display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px;background:var(--card);border:1px solid var(--hl);border-radius:14px;box-shadow:var(--sh);padding:16px 18px;margin:18px 0}
.cx-index-cta p{margin:0;flex:1;min-width:240px;color:#cfe0ec}
.cx-index-cta .btn{margin:0}
.cx-index-find{display:flex;align-items:center;gap:12px;margin:18px 0 6px;max-width:520px}
.cx-index-find input{flex:1;min-width:0;height:44px;background:var(--bg2);border:1px solid var(--hl2);color:var(--txt);border-radius:10px;padding:0 14px;font:inherit}
.cx-index-find input:focus{outline:2px solid var(--acc);border-color:transparent}

/* codes index letter groups */
body.cxp .hc, body.cxp [data-cx-sec]{scroll-margin-top:calc(var(--hh,60px) + var(--bh,100px) + 12px)}
.cx-letters{display:flex;flex-direction:column;gap:8px}
.cx-letters .sx{margin-top:28px}
.cx-letters .sx:first-child{margin-top:8px}
.cx-letters .sx-h{margin-bottom:12px;padding-bottom:8px}
.cx-letters .sx-h h2{font-size:1.15rem;letter-spacing:.06em}
.cx-chip.is-letter{width:34px;padding:0;justify-content:center;font-weight:600}
@media(min-width:760px){body.cxp .hgrid{grid-template-columns:repeat(3,1fr);gap:18px}}

@media(min-width:760px){
.cx-stats{display:flex;flex-wrap:wrap}
.cx-bar{top:var(--hh,60px)}
.cx-bar .wrap{display:flex;align-items:center;gap:16px}
.cx-find{height:auto;flex:0 0 280px;overflow:visible}
.cx-find .cx-count{display:none}
.cx-chips{flex:1;min-width:0;padding:10px 0}
.cg-grid{grid-template-columns:minmax(0,1fr);gap:14px}
.cx-none{grid-template-columns:repeat(2,1fr)}
.cx-how{grid-template-columns:repeat(2,1fr)}
}
@media(min-width:1040px){.cx-none{grid-template-columns:repeat(3,1fr)}}

/* ===== Codes hub refresh: cleaner, tighter. Scoped to body.cxh (the hub only) because the stat boxes, section
   headings and chips above are shared with the games, guides and macros hubs. ===== */
body.cxh .hh{padding:28px 0 24px}
body.cxh .hh h1{margin-bottom:10px}
body.cxh .hh-lede{margin-bottom:18px;font-size:1.02rem}
body.cxh .cx-stats{gap:8px;margin-bottom:14px}
body.cxh .cx-stats li{background:rgba(10,15,20,.5);border-color:var(--hl);padding:8px 14px}
body.cxh .cx-stats b{font-size:1.4rem;line-height:1.15}
body.cxh .cx-stats b.cx-stat-ok{color:#4ade80}
body.cxh .cx-note{margin-bottom:12px;font-size:.9rem}
body.cxh .cx-toc{padding-top:14px}
body.cxh .cx-toc-box{padding:12px 16px;gap:10px;background:transparent}
body.cxh .cx-feat{padding-top:14px}
body.cxh .cx-feat-box{padding:16px 20px;gap:12px;border-radius:14px;box-shadow:none}
body.cxh .cx-feat h2{font-size:1.25rem}
body.cxh main .sx{margin-top:36px}
body.cxh main .sx:first-child{margin-top:20px}
body.cxh main .sx-h{padding-bottom:8px;margin-bottom:10px}
body.cxh main .sx-h h2{font-size:1.25rem}
body.cxh .sx-intro{margin:0 0 14px;font-size:.9rem}
body.cxh .cg{border-radius:12px;box-shadow:none}
body.cxh .cg-h{gap:10px;margin-bottom:6px}
body.cxh .cx-ic.m{width:40px;height:40px;border-radius:10px;box-shadow:none}
body.cxh .cg h3{font-size:1rem}
body.cxh .cg-code:first-child{border-top:0}
body.cxh .cg-code .cx-code{justify-self:start}
/* Trending now: one full-width card per game with the codes in two columns inside it. Cards only ever sit above and
   below each other, never side by side, so a short card can't leave a hole next to a tall one. */
@media(min-width:760px){
body.cxh .cg-grid.cg-trend{grid-template-columns:minmax(0,1fr)}
body.cxh .cg-grid .cg-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:28px}
body.cxh .cg-grid .cg-code:nth-child(2){border-top:0}
}
body.cxh .cg-code .rw{font-size:.84rem;color:#a9bccb}
body.cxh .cg details{margin-top:4px}
body.cxh .cg summary{padding:5px 0;font-size:.82rem;color:#a9bccb}
body.cxh .cg-f{padding-top:8px;margin-top:auto;border-top:1px solid var(--hl);font-size:.84rem}
body.cxh .cg-f a{border-bottom:0;color:var(--acc)}
body.cxh .cg-f a:hover{text-decoration:underline}
body.cxh .cg.cg-ref{padding:8px 16px}
@media(max-width:759px){.cg.cg-ref{flex-wrap:wrap;row-gap:2px;padding:10px 14px}.cg-ref .cg-m{margin-left:46px;flex-basis:100%}}
body.cxh .cx-none{gap:8px}
body.cxh .cx-none li{padding:9px 12px;border-radius:10px}
body.cxh .cx-how{gap:10px}
body.cxh .cx-how li{box-shadow:none;border-radius:12px;padding:12px 14px 12px 52px}
body.cxh .cx-how li:before{left:14px;top:12px}
body.cxh .faq details{border-radius:10px}
@media(max-width:759px){
body.cxh .hh{padding:20px 0 18px}
body.cxh .cx-stats b{font-size:1.2rem}
body.cxh main .sx{margin-top:28px}
}
@media(max-width:759px){
body.cxp{--hh:0px}
/* relative (not static) keeps the phone header in normal flow but lets its z-index:5 apply, so the open
   Games/Events dropdown panels paint above the hero (.ix-hero .wrap is position:relative;z-index:1) */
body.cxp header.top{position:relative}
.cx-bar{--cxs:56px}.cx-find{padding-top:8px;padding-bottom:0}
.cg-code{grid-template-columns:minmax(0,1fr);gap:4px}
.cx-code code{font-size:.82rem}
.cg{padding:12px 14px 10px}
}
"""

JS = r"""(function(){
var d=document,$=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||d).querySelectorAll(s))};
var hdr=$('header.top'),bar=$('.cx-bar');
function metrics(){var r=d.documentElement.style;if(hdr)r.setProperty('--hh',hdr.offsetHeight+'px');if(bar){var f=$('.cx-find',bar),chips=$('.cx-chips',bar);var h=chips?chips.offsetHeight:0;if(window.innerWidth>=760&&f)h=Math.max(h,f.offsetHeight);r.setProperty('--bh',h+'px')}}
metrics();window.addEventListener('resize',metrics);
/* copy buttons */
function flash(b,ok){var t=b.textContent;b.textContent=ok?'Copied':'Press Ctrl+C';b.classList.toggle('done',ok);setTimeout(function(){b.textContent='Copy';b.classList.remove('done')},1400)}
function legacy(text){var a=d.createElement('textarea');a.value=text;a.setAttribute('readonly','');a.style.position='fixed';a.style.opacity='0';d.body.appendChild(a);a.select();var ok=false;try{ok=d.execCommand('copy')}catch(e){}d.body.removeChild(a);return ok}
$$('.cx-copy').forEach(function(b){b.hidden=false;b.addEventListener('click',function(){var text=b.getAttribute('data-copy');if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(function(){flash(b,true)},function(){flash(b,legacy(text))})}else flash(b,legacy(text))})});
/* filter (text search, plus optional category chips with data-filter) */
var input=$('[data-cx-filter]'),fchips=$$('.cx-chip[data-filter]'),filt='all';
function setFilt(f){filt=f;fchips.forEach(function(c){c.setAttribute('aria-pressed',c.getAttribute('data-filter')===f?'true':'false')})}
if(input||fchips.length){
 var items=input?$$(input.getAttribute('data-items')):$$('[data-card],[data-card-chip]'),secs=$$('[data-cx-sec]'),wraps=$$('[data-cx-wrap]'),empty=$('#cx-empty'),count=$('#cx-count');
 var total=items.filter(function(e){return e.hasAttribute('data-card')}).length||items.length;
 function kindOk(e){if(filt==='all')return true;var k=' '+(e.getAttribute('data-kind')||'')+' ';return k.indexOf(' '+filt+' ')>-1}
 function run(){var q=input?input.value.trim().toLowerCase():'',terms=q?q.split(/\s+/):[],shown=0,hits=0,filtering=!!q||filt!=='all';
  items.forEach(function(e){var s=e.getAttribute('data-search')||'',ok=terms.every(function(t){return s.indexOf(t)>-1})&&kindOk(e);e.hidden=!ok;if(ok&&(e.hasAttribute('data-card')||!d.querySelector('[data-card]')))shown++;if(ok&&(e.hasAttribute('data-card')||e.hasAttribute('data-promo')||!d.querySelector('[data-card]')))hits++});
  secs.forEach(function(s){var any=$$('[data-card],[data-ref]',s).some(function(e){return !e.hidden});s.hidden=!any&&filtering});
  /* hide a chip-group label when every chip under it is filtered out */
  var lis=$$('.cx-chips>li');lis.forEach(function(l,i){if(!l.hasAttribute('data-grp'))return;var any=false;for(var j=i+1;j<lis.length&&!lis[j].hasAttribute('data-grp');j++){if(!lis[j].hidden){any=true;break}}l.hidden=!any&&filtering});
  wraps.forEach(function(w){w.hidden=!$$('[data-cx-sec]',w).some(function(s){return !s.hidden})&&filtering});
  if(empty)empty.classList.toggle('show',filtering&&hits===0);
  if(count)count.textContent=filtering?(shown+' of '+total+' games'):'';
 }
 fchips.forEach(function(c){c.addEventListener('click',function(ev){ev.preventDefault();var f=c.getAttribute('data-filter');setFilt(filt===f&&f!=='all'?'all':f);run()})});
 if(input){input.addEventListener('input',run);var form=input.form;if(form)form.addEventListener('submit',function(e){e.preventDefault()});}
 run();
}
/* scroll spy: highlight the chip for the game card under the bar and keep it visible in the bar */
var chips=$$('.cx-chip[data-for]');
if(chips.length&&bar){
 var byId={};chips.forEach(function(c){byId[c.getAttribute('data-for')]=c});
 var cards=$$('[data-card]').filter(function(e){return e.id&&byId[e.id]}),cur=null,list=$('.cx-chips'),busy=false,lock=0;
 function mark(c){if(c===cur)return;if(cur)cur.removeAttribute('aria-current');cur=c;if(!c)return;c.setAttribute('aria-current','true');
  if(list&&list.scrollWidth>list.clientWidth){var l=c.parentNode.offsetLeft-list.offsetLeft-24;list.scrollTo({left:Math.max(0,l),behavior:'smooth'})}}
 chips.forEach(function(c){c.addEventListener('click',function(){lock=Date.now()+1800;mark(c)})});
 function spy(){busy=false;if(Date.now()<lock)return;var line=bar.getBoundingClientRect().bottom+28,best=null,bt=-1e9;
  if(bar.getBoundingClientRect().top>(parseFloat(getComputedStyle(d.body).getPropertyValue("--hh"))||0)+2){mark(null);return}
  cards.forEach(function(e){if(e.hidden)return;var t=e.getBoundingClientRect().top;if(t<=line&&t>bt){bt=t;best=e}});
  mark(best?byId[best.id]:null)}
 window.addEventListener('scroll',function(){if(!busy){busy=true;requestAnimationFrame(spy)}},{passive:true});spy();
}
/* back to top */
var top=$('.cx-top');
if(top){var tick=false;window.addEventListener('scroll',function(){if(tick)return;tick=true;requestAnimationFrame(function(){top.classList.toggle('show',window.scrollY>700);tick=false})},{passive:true})}
})();
"""


def hero_html(kicker, h1, lede, stats, note, byline):
    """The codes-hub hero: blurred .hh background, kicker, H1, lede, stat boxes, current-note, byline."""
    items = "".join((f'<li><b class="{st[2]}">{st[0]}</b>{st[1]}</li>' if len(st) > 2 else f"<li><b>{st[0]}</b>{st[1]}</li>") for st in stats)
    return f"""<section class="hh" id="top"><div class="wrap">{{CRUMBS}}<div class="hh-in" style="max-width:720px">
<p class="hh-kicker">{kicker}</p>
<h1>{h1}</h1>
<p class="hh-lede">{lede}</p>
<ul class="cx-stats">{items}</ul>
<p class="cx-note">{note}</p>
<p class="hh-meta">{byline}</p>
</div></div></section>"""

def bar_html(chips, placeholder="Search a game or a code", label="Jump to a game", items="[data-card],[data-card-chip]"):
    return f"""<div class="cx-bar" role="navigation" aria-label="{label}"><div class="wrap">
<form class="cx-find" role="search" onsubmit="return false"><label for="cx-q">Search games or codes</label><input id="cx-q" type="search" placeholder="{placeholder}" autocomplete="off" data-cx-filter data-items="{items}"><span class="cx-count" id="cx-count" aria-live="polite"></span></form>
<ul class="cx-chips">{chips}</ul></div></div>"""

def current_note(phrase, href):
    ctx = "the December codes hub" if href == "#how" else "the Roblox codes directory"
    return (f'<strong>How current is {ctx}?</strong> Lists here are {phrase}, with each game showing its exact last-checked date. '
            f'Expired codes move to that game\'s expired list. <a href="{href}">How we check and update codes</a>')

def byline_html(updated_iso, updated_human, published=None, extra=""):
    pub = f' · Published <time datetime="{published[0]}">{published[1]}</time>' if published else ""
    mid = f" · {extra}" if extra else ""
    return (f'By <a href="about.html" rel="author">Fridge</a>{pub}{mid}'
            f' · <strong>Last updated: <time datetime="{updated_iso}">{updated_human}</time></strong>')

# --- parsing the codes pages ---------------------------------------------------------------------
_ROW = re.compile(r'<tr>\s*<td><code(?:\s[^>]*)?>(.*?)</code></td>\s*<td>(.*?)</td>', re.S)

def _txt(s):
    return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def parse_codes(body):
    """Return (working, expired, table_rows). working = [(code, reward)] from the first table under
    id="active". expired = unique codes named in the expired section (before its first h3) plus any
    table captioned Expired inside the active section. table_rows counts data rows in that first table."""
    m = re.search(r'<h2 id="active">.*?</h2>(.*?)(?=<h2 )', body, re.S)
    working, rows = [], 0
    act = m.group(1) if m else ""
    t = re.search(r"<table>(.*?)</table>", act, re.S)
    if t:
        rows = max(0, len(re.findall(r"<tr>", t.group(1))) - 1)
        for code, reward in _ROW.findall(t.group(1)):
            working.append((_txt(code), _txt(reward)))
    expired = []
    e = re.search(r'<h2 id="expired">.*?</h2>(.*?)(?=<h2 )', body, re.S)
    parts = [re.split(r"<h3", e.group(1))[0]] if e else []
    for tb in re.findall(r"<table>(.*?)</table>", act, re.S):
        cap = re.search(r"<caption>(.*?)</caption>", tb, re.S)
        if cap and _txt(cap.group(1)).lower().startswith("expired"):
            parts.append(tb)
    seen = {c for c, _ in working}
    for p in parts:
        for c in re.findall(r"<code(?:\s[^>]*)?>(.*?)</code>", p, re.S):
            c = _txt(c)
            if c and c not in seen:
                seen.add(c); expired.append(c)
    return working, expired, rows

_PROMO_ROW = re.compile(r'<tr>\s*<td>(?:<span[^>]*>)?<code(?:\s[^>]*)?>(.*?)</code>.*?</td>\s*<td>(.*?)</td>', re.S)

def _promo_working(body):
    """Working codes from the first table under id="active" of the promo page (its code cells are wrapped in a span)."""
    m = re.search(r'<h2 id="active">.*?</h2>(.*?)(?=<h2 )', body, re.S)
    t = re.search(r"<table>(.*?)</table>", m.group(1), re.S) if m else None
    return [(_txt(c), _txt(r)) for c, r in _PROMO_ROW.findall(t.group(1))] if t else []

NO_CODE_REASON = {None: "No code system in the game", 0: "No working codes confirmed right now"}

def build_hub(env, g):
    esc, human, g_mod = env["esc"], env["human"], env["g_mod"]
    BY, guides, all_games, counts = env["BY"], env["guides"], env["all_games"], env["code_counts"]
    game_of, base, HL = env["game_of"], env["BASE"], env["HL"]
    checked = env["codes_checked"]
    icons = {i["name"]: i for i in all_games}

    # The Roblox promo codes page is platform codes (roblox.com/redeem), not a game, so it is not listed
    # as a game with or without codes. Its one working code is read from the page and shown in the promo box.
    promo_pg = BY[PROMO_SLUG]
    promo_work = _promo_working(promo_pg["body"])
    if len(promo_work) != 1:
        raise SystemExit(f"codes hub: the promo box is written for exactly one working promo code, {PROMO_SLUG} lists {len(promo_work)}; update build_hub")
    promo_code, promo_reward = promo_work[0]
    promo_date = g_mod(promo_pg)

    games = []
    for x in guides:
        if x["cat"] != "Codes" or x["slug"] in (HUB_SLUG, PROMO_SLUG):
            continue
        working, expired, rows = parse_codes(x["body"])
        c = counts.get(x["slug"], x.get("code_count"))
        if working:
            if c is not None and c != len(working):
                raise SystemExit(f"codes hub: {x['slug']} parsed {len(working)} codes, page count says {c}")
            if rows != len(working):
                raise SystemExit(f"codes hub: {x['slug']} has {rows} table rows but {len(working)} parsed codes")
        elif c:
            raise SystemExit(f"codes hub: {x['slug']} says {c} working codes but none parsed")
        name = game_of(x)
        games.append(dict(g=x, slug=x["slug"], name=name, short=name, working=working, expired=expired, count=c,
                          date=g_mod(x), icon=icons.get(name)))
    games.sort(key=lambda r: r["name"].lower())

    def ic(r, size):
        it = r["icon"] or {}
        if it.get("img"):
            return f'<span class="cx-ic {size}"><img src="{esc(it["img"])}" alt="" width="64" height="64" loading="lazy"></span>'
        return f'<span class="cx-ic {size}" style="--ph:{it.get("color", "#ffb020")}" aria-hidden="true">{esc(it.get("initials", r["name"][:2].upper()))}</span>'

    def code_chip(code, old=False):
        c = esc(code)
        if old:
            return f'<span class="cx-code is-old"><code class="code-off">{c}</code></span>'
        return (f'<span class="cx-code"><code class="code-on">{c}</code><button type="button" class="cx-copy" data-copy="{c}" aria-label="Copy code {c}" hidden>Copy</button></span>')

    def code_row(code, reward):
        return (f'<li class="cg-code">{code_chip(code)}<span class="rw">{esc(reward) if reward else "Reward listed on the game page"}</span></li>')

    def card(r):
        n = len(r["working"])
        cap = FEATURED_MAX_SHOWN + 1 if n <= FEATURED_MAX_SHOWN + 1 else FEATURED_MAX_SHOWN   # never hide just one code behind "Show all"
        shown, rest = r["working"][:cap], r["working"][cap:]
        lst = "".join(code_row(c, w) for c, w in shown)
        more = (f'<details><summary>Show all {n} working codes</summary><ul class="cg-list">{"".join(code_row(c, w) for c, w in rest)}</ul></details>'
                if rest else "")
        exp = ""
        if r["expired"]:
            ex = r["expired"]
            chips = "".join(f'<li>{code_chip(c, True)}</li>' for c in ex[:EXPIRED_MAX_SHOWN])
            tail = (f'<p class="cg-exp-note">Showing {EXPIRED_MAX_SHOWN} of {len(ex)}. The full expired list is on the <a href="{r["slug"]}.html#expired">{esc(r["name"])} codes page</a>.</p>'
                    if len(ex) > EXPIRED_MAX_SHOWN else "")
            exp = (f'<details><summary>Expired codes ({len(ex)})</summary><ul class="cg-exp-list">{chips}</ul>{tail}</details>')
        search = (r["name"] + " " + " ".join(c for c, _ in r["working"])).lower()
        return (f'<article class="cg" id="g-{r["slug"]}" data-card data-search="{esc(search)}">'
                f'<header class="cg-h">{ic(r, "m")}<div><h3><a href="{r["slug"]}.html">{esc(r["name"])} codes</a></h3>'
                f'<p class="cg-m"><span class="ok">{n} working code{"s" if n != 1 else ""}</span> · Last checked <time datetime="{r["date"]}">{human(r["date"])}</time></p></div></header>'
                f'<ul class="cg-list" aria-label="Working {esc(r["name"])} codes">{lst}</ul>{more}{exp}'
                f'<p class="cg-f"><a href="{r["slug"]}.html">Requirements, sources and expired list →</a></p></article>')

    def none_row(r):
        why = NO_CODE_REASON.get(r["count"], NO_CODE_REASON[0])
        search = (r["name"] + " no codes").lower()
        return (f'<li id="g-{r["slug"]}" data-card data-search="{esc(search)}">{ic(r, "r")}<div><a href="{r["slug"]}.html">{esc(r["name"])} codes</a>'
                f'<small><span class="status-off">{why}</span> · checked <time datetime="{r["date"]}">{human(r["date"])}</time></small></div></li>')

    trend_slugs = [s for s in HL.TRENDING_CARDS + HL.TRENDING_MORE if s in BY and BY[s]["cat"] == "Codes"]
    with_codes = [r for r in games if r["working"]]
    trending = [r for s in trend_slugs for r in with_codes if r["slug"] == s]
    az = [r for r in with_codes if r not in trending]
    nocodes = [r for r in games if not r["working"]]
    total_codes = sum(len(r["working"]) for r in with_codes)

    def chip(r, anchor=True):
        n = len(r["working"])
        # a game that is also in Trending now keeps its scroll-spy link on the trending chip only
        attrs = f' data-for="g-{r["slug"]}"' if anchor else ""
        return (f'<li data-card-chip data-search="{esc(r["name"].lower())}"><a class="cx-chip" href="#g-{r["slug"]}"{attrs}>'
                f'{ic(r, "s")}{esc(r["name"])}{f" <small>{n}</small>" if n else ""}</a></li>')

    def grp(label):
        return f'<li class="cx-grp" data-grp aria-hidden="true">{label}</li>'

    promo_chip = ('<li data-card-chip data-search="roblox promo codes promo code redeem '
                  + esc(promo_code.lower()) + '"><a class="cx-chip is-promo is-text" href="#promo">Roblox promo codes <small>1</small></a></li>')
    az_all = with_codes   # every game with working codes, alphabetical; trending ones are included
    chip_items = (grp("Promo") + promo_chip
                  + (grp("Trending") + "".join(chip(r) for r in trending) if trending else "")
                  + grp("A–Z") + "".join(chip(r, anchor=r not in trending) for r in az_all)
                  + (grp("No codes") + "".join(chip(r) for r in nocodes) if nocodes else ""))

    def sec(sid, title, intro, body, extra="", filt=False):
        return (f'<section class="sx" id="{sid}" aria-labelledby="{sid}-h"{" data-cx-sec" if filt else ""}><div class="sx-h"><h2 id="{sid}-h">{title}</h2>'
                f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">↑</span></a></div>'
                + (f'<p class="sx-intro">{intro}</p>' if intro else "") + body + extra + '</section>')

    phrase = recheck_phrase()
    checked_iso = env.get("codes_checked_iso") or "2026-12-03"
    hero = hero_html(
        "Codes hub · December 2026", esc(g["h1"]),
        f"Copy working codes for {len(with_codes)} Roblox games in one place. Codes are updated frequently, and every one is confirmed by at least two sources before it appears here. Roblox's own promo codes are listed separately below.",
        [(total_codes, "working game codes", "cx-stat-ok"), (len(with_codes), "games with codes"), (len(games), "games tracked"),
         (f'<time datetime="{checked_iso}">{checked}</time>', "game codes last checked")],
        current_note(phrase, "#how"),
        byline_html(g_mod(g), human(g_mod(g)), published=(g["date"], human(g["date"]))))
    bar = bar_html(chip_items, items="[data-card],[data-card-chip],[data-ref],[data-promo]")

    def ref_card(r):
        n = len(r["working"])
        return (f'<article class="cg cg-ref" data-ref data-search="{esc(r["name"].lower())}">{ic(r, "r")}'
                f'<h3><a href="#g-{r["slug"]}">{esc(r["name"])} codes</a></h3>'
                f'<p class="cg-m"><span class="ok">{n} working code{"s" if n != 1 else ""}</span> · <a href="#g-{r["slug"]}">listed in Trending now ↑</a></p>'
                f'</article>')

    sections = ""
    if trending:
        sections += sec("trending", "Trending now",
            f"Games on Roblox's trending charts when we checked on {HL.TRENDING_CHECKED_HUMAN}, with codes that are working today. They also appear in the A to Z list below.",
            f'<div class="cg-grid cg-trend">{"".join(card(r) for r in trending)}</div>', filt=True)
    sections += sec("games", "All games, A to Z",
        f"All {len(az_all)} games with working codes, in alphabetical order. "
        + (f"The {len(trending)} trending games ({', '.join(esc(r['name']) for r in trending)}) have their codes in Trending now above, so here they link up to their cards. " if trending else "")
        + "Each card links to the game's own codes page.",
        f'<div class="cg-grid">{"".join(ref_card(r) if r in trending else card(r) for r in az_all)}</div>', filt=True)
    sections += sec("nocodes", "No working codes right now",
        "These games either have no code system or have no code that two sources confirm today. They stay listed so you can check back.",
        f'<ul class="cx-none">{"".join(none_row(r) for r in nocodes)}</ul>', filt=True)

    empty = '<p class="cx-empty" id="cx-empty">No game or code matches that search. Try a shorter name, or <a href="tag-codes.html">browse every codes page</a>.</p>'

    # Featured platform promo box: sits right after the hero (H1 + intro), before the game chips.
    promo = f"""<section class="cx-feat" id="promo" aria-labelledby="promo-h" data-promo data-search="roblox promo codes promo code redeem {esc(promo_code.lower())} {esc(promo_reward.lower())}"><div class="wrap"><div class="cx-feat-box">
<div><p class="cx-feat-k">Featured · Roblox promo codes</p>
<h2 id="promo-h">Roblox promo codes for Roblox itself</h2>
<p>Platform promo codes come from Roblox and are redeemed at <strong>roblox.com/redeem</strong>, not inside a game. As of {human(promo_date)}, {esc(promo_code)} is the only one that the trackers we checked agree still works.</p>
<a class="cx-feat-more" href="{PROMO_SLUG}.html">All Roblox promo codes: working, expired and disputed <span aria-hidden="true">→</span></a></div>
<div class="cx-feat-code"><span class="cx-code"><code class="code-on">{esc(promo_code)}</code><button type="button" class="cx-copy" data-copy="{esc(promo_code)}" aria-label="Copy code {esc(promo_code)}" hidden>Copy</button></span><span class="cx-pill ok">Working</span><span class="rw">{esc(promo_reward)}</span></div>
</div></div></section>"""

    def toc_link(href, label, extra="", cls=""):
        return f'<li><a href="{href}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{label}{f" <small>{extra}</small>" if extra else ""}</a></li>'
    toc = ('<nav class="cx-toc" aria-label="On this page"><div class="wrap"><div class="cx-toc-box"><p class="cx-toc-k">On this page</p>'
           '<div class="cx-toc-row"><span>Find codes</span><ul>'
           + toc_link("#promo", "Roblox promo code", "1 working", "is-promo")
           + (toc_link("#trending", "Trending now", f"{len(trending)} games") if trending else "")
           + toc_link("#games", "All games, A to Z", f"{len(az_all)} games")
           + (toc_link("#nocodes", "No working codes", f"{len(nocodes)} games") if nocodes else "")
           + '</ul></div><div class="cx-toc-row"><span>How it works</span><ul>'
           + toc_link("#how", "How we check") + toc_link("#redeem", "How to redeem") + toc_link("#new", "Where codes come from")
           + toc_link("#expired", "Why codes expire") + toc_link("#safety", "Safety") + toc_link("#faq", "FAQ") + toc_link("#sources", "Sources")
           + '</ul></div></div></div></nav>')

    steps = [
        ("Collect", "We read each game's official channels, such as its Roblox page, Discord and X account, plus several public code trackers. The sources we used are listed on every game's own page."),
        ("Confirm with two sources", "A code goes in the working list only when at least two independent sources agree it works, or the developer posted it. Codes only one source lists, or that sources disagree on, are kept off the working list."),
        ("Recheck", f"Codes pages are {phrase}, and again when a game ships an update that usually brings new codes. We don't promise a fixed schedule, because developers release and retire codes on their own timing."),
        ("Move expired codes", "When sources mark a code expired, or the game rejects it, it moves out of the working list and into that game's expired list so nobody wastes time on it."),
        ("Show the date", "The \"Last checked\" date on each game card is the date that page was last reviewed. We never show a made-up timer."),
        ("Take corrections", 'Spotted a dead code or a new one? <a href="contact.html">Send us a correction</a> and we will check it against our two-source rule before changing a page.'),
    ]
    how = sec("how", "How we check and update codes",
        f"Every code on this page comes from the same process. The most recent full check of the game codes was on {checked}. The Roblox promo codes page was last checked on {human(promo_date)}.",
        '<ol class="cx-how">' + "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in steps) + "</ol>")

    redeem = sec("redeem", "How to redeem Roblox game codes", None, """<div class="cx-prose"><ol class="steps">
<li><strong>Open the game</strong> the code is for. Game codes only work in their own game.</li>
<li><strong>Find the code box.</strong> Look for a Codes, Rewards, gift or X (Twitter) button, a Shop tab, or a code area in the lobby. A few games use chat commands instead.</li>
<li><strong>Enter the code exactly.</strong> Use the Copy button, and remove trailing spaces. Some games are case-sensitive.</li>
<li><strong>Redeem</strong> and check your inventory or currency.</li>
</ol>
<p>Each game's page has the exact steps for that game, including level requirements. Gift card PINs are different again; see <a href="redeem-roblox-gift-card.html">how to redeem a Roblox gift card</a>.</p></div>""")

    new = sec("new", "Where new Roblox codes come from", None, """<div class="cx-prose"><ul>
<li><strong>Game updates and milestones</strong> (likes, favorites, visits) are the most common trigger.</li>
<li><strong>Official Discord servers, X accounts and Roblox communities</strong> of the developer.</li>
<li><strong>The game's description or title</strong> on Roblox, which often mentions a new update.</li>
<li><strong>Public code trackers</strong>, which we use only as one of the two sources a code needs.</li>
</ul></div>""")

    expired = sec("expired", "Why codes expire", None, """<div class="cx-prose"><p>Most codes last days or weeks, some only hours (Fisch's November 7 codes expired by November 9 and its Thanksgiving and Advent codes ended on December 1, per the Fisch Wiki). Some have limited stock: the Steal a Brainrot wiki notes limited-stock codes during Admin Abuse events. If a code says invalid, it has usually expired; open that game's card and check its expired list before assuming you typed it wrong.</p></div>""")

    safety = sec("safety", "Safety warnings", None, """<div class="callout warn"><strong>Stay safe:</strong> no code gives free Robux; Roblox says free Robux codes don't exist. Never use code generators, never log in to any site except roblox.com, never download "code tools" or scripts, and never paste anything into your browser console. Real codes are typed into the game itself.</div>""")

    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in g["faq"])
    faq = f'<section class="sx faq" id="faq" aria-labelledby="faq-h"><div class="sx-h"><h2 id="faq-h">Roblox codes FAQ</h2><a class="sx-top" href="#top">Back to top <span aria-hidden="true">↑</span></a></div>{faq_html}</section>'
    srcs = '<section class="sx" id="sources" aria-labelledby="src-h"><div class="sx-h"><h2 id="src-h">Sources</h2><a class="sx-top" href="#top">Back to top <span aria-hidden="true">↑</span></a></div><ul>' + "".join(
        f'<li><a href="{u}" rel="noopener" target="_blank">{esc(n)}</a></li>' for n, u in g["sources"]) + "</ul></section>"
    more = ('<p class="sx-also" style="margin-top:28px">Want pages instead of codes? <a href="tag-codes.html">Roblox Codes by Game</a> lists every codes page and walkthrough. '
            'Looking for more? Browse <a href="guides.html">all guides</a> or <a href="games.html">every game</a>.</p>')

    main = f'<main class="wrap" id="cx-main">{empty}{sections}{how}{redeem}{new}{expired}{safety}{faq}{srcs}{more}</main>'
    top = '<a class="cx-top" href="#top" aria-label="Back to top">↑</a>'
    return hero + toc + promo + bar + main + top + f'<script src="assets/codes-hub.js?v={env["asset_ver"]()}" defer></script>', games, trending, az, nocodes


INDEX_H1 = "Roblox Codes by Game: Every Codes Page"
INDEX_LEDE = ("This is the index of every Roblox codes page on Fridge, organized by game. "
              "Open a page for that game's working list, requirements and sources, or use the codes hub to copy every working code in one place.")

def letter_key(name):
    ch = (name or "").lstrip()[:1].upper()
    return ch if ch.isalpha() else "0-9"

def build_index(env, pages, hc):
    """tag-codes.html: the same hero and sticky bar as the codes hub, then a card index of every codes page."""
    esc, human = env["esc"], env["human"]
    all_games, counts = env["all_games"], env["code_counts"]
    game_of, g_mod = env["game_of"], env["g_mod"]
    checked = env["codes_checked"]
    checked_iso = env.get("codes_checked_iso") or "2026-12-03"
    updated = env["updated"]
    updated_human = env["updated_human"]
    icons = {i["name"]: i for i in all_games}

    def ic(name, size, item=None, logo=False):
        if logo:
            return f'<span class="cx-ic {size}"><img src="assets/logo.svg" alt="" width="64" height="64" loading="lazy"></span>'
        it = item if item is not None else icons.get(name) or {}
        if it.get("img"):
            return f'<span class="cx-ic {size}"><img src="{esc(it["img"])}" alt="" width="64" height="64" loading="lazy"></span>'
        return f'<span class="cx-ic {size}" style="--ph:{it.get("color", "#ffb020")}" aria-hidden="true">{esc(it.get("initials", (name or "RG")[:2].upper()))}</span>'

    rows = []
    for g in pages:
        name = "Codes hub" if g["slug"] == HUB_SLUG else game_of(g)
        letter = letter_key(game_of(g))  # hub (game "Roblox") lands under R, but is pulled into Featured below
        working, expired, _ = parse_codes(g["body"]) if g["slug"] != HUB_SLUG else ([], [], 0)
        c = None if g["slug"] == HUB_SLUG else counts.get(g["slug"], g.get("code_count"))
        search = " ".join([g["title"], g["h1"], g["game"], name, " ".join(c0 for c0, _ in working)]).lower()
        if g["slug"] == HUB_SLUG:
            search += " codes hub all games"
        rows.append(dict(g=g, slug=g["slug"], name=name, letter=letter, working=working, count=c,
                         search=search, icon=icons.get(game_of(g))))

    # Hub stays in its letter group (R) so the grid is a pure A–Z of every codes page.
    rows.sort(key=lambda r: (r["letter"] == "0-9", r["letter"], r["slug"] != HUB_SLUG, r["name"].lower()))
    az = rows


    n_pages = len(rows)
    n_with = sum(1 for r in rows if r["working"])
    n_codes = sum(len(r["working"]) for r in rows)

    def chip(r):
        n = len(r["working"])
        label = esc(r["name"])
        badge = f" <small>{n}</small>" if n else ""
        return (f'<li data-card-chip data-search="{esc(r["search"])}"><a class="cx-chip" href="#g-{r["slug"]}" data-for="g-{r["slug"]}">'
                f'{ic(r["name"], "s", r["icon"], logo=r["slug"]==HUB_SLUG)}{label}{badge}</a></li>')

    seen = []
    for r in az:
        if r["letter"] not in seen:
            seen.append(r["letter"])
    letter_chips = []
    for L in seen:
        names = " ".join(r["search"] for r in az if r["letter"] == L)
        letter_chips.append(
            f'<li data-card-chip data-search="{esc(names)}"><a class="cx-chip is-text is-letter" href="#letter-{L}" data-for="letter-{L}">{esc(L) if L != "0-9" else "#"}</a></li>')
    chips = "".join(letter_chips) + '<li class="cx-sep" aria-hidden="true"></li>' + "".join(chip(r) for r in az)

    phrase = recheck_phrase()
    hero = hero_html(
        "Roblox Codes · By Game", esc(INDEX_H1), INDEX_LEDE,
        [(n_pages, "codes pages"), (n_with, "games with working codes"), (n_codes, "total working codes"),
         (f'<time datetime="{checked_iso}">{checked}</time>', "latest check")],
        current_note(phrase, f"{HUB_SLUG}.html#how"),
        byline_html(updated, updated_human))

    bar = bar_html(chips, label="Jump to a letter or a game")

    cta = (f'<div class="cx-index-cta" id="hub"><p><strong>Looking for the codes themselves?</strong> The codes hub lists every working code, with copy buttons, '
           f'for {n_with} games ({n_codes} codes in total). This page is the index of every codes page.</p>'
           f'<a class="btn" href="{HUB_SLUG}.html">Open the codes hub</a></div>')

    def mark(r):
        card = hc(r["slug"], search=True)
        if " data-card" not in card:
            card = card.replace('<article class="hc"', f'<article class="hc" id="g-{r["slug"]}" data-card', 1)
        else:
            card = card.replace('<article class="hc"', f'<article class="hc" id="g-{r["slug"]}"', 1)
        return card

    groups = []
    current = None
    block = []
    def flush():
        if not current:
            return
        body = f'<div class="hgrid">{"".join(block)}</div>'
        groups.append(
            f'<section class="sx" id="letter-{current}" aria-labelledby="letter-{current}-h" data-cx-sec>'
            f'<div class="sx-h"><h2 id="letter-{current}-h">{esc(current) if current != "0-9" else "0–9"}</h2>'
            f'<a class="sx-top" href="#top">Back to top <span aria-hidden="true">↑</span></a></div>{body}</section>')
    for r in az:
        if r["letter"] != current:
            flush(); current = r["letter"]; block = []
        block.append(mark(r))
    flush()

    empty = '<p class="cx-empty" id="cx-empty">No codes page matches that search. Try a shorter game name, or <a href="'+HUB_SLUG+'.html">open the codes hub</a>.</p>'
    others = env.get("others") or ""
    footer = (f'<p class="sx-also" style="margin-top:28px">More categories: {others} · <a href="guides.html">All guides</a></p>' if others else "")
    main = f'<main class="wrap" id="cx-main">{cta}{empty}<div class="cx-letters">{"".join(groups)}</div>{footer}</main>'
    top = '<a class="cx-top" href="#top" aria-label="Back to top">↑</a>'
    return hero + bar + main + top + f'<script src="assets/codes-hub.js?v={env["asset_ver"]()}" defer></script>', n_pages, n_with, n_codes

CSS += r"""
/* promo codes page: keep each code on one line next to its Copy button */
.post .cx-code{white-space:nowrap}
.post .cx-code code{white-space:nowrap;overflow-wrap:normal}
/* promo codes tables: keep columns wide enough on phones so notes don't stretch rows */
.table-wrap:has(> table > caption:first-child):has(.cx-code) > table{min-width:720px}
"""
