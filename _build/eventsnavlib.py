"""Header "Events" dropdown (Daniel, December 18, 2026: "make the events have a drop down and giftsplosion 2026 is one of them").

Mirrors the Games dropdown pattern: the Events label still links to tag-events.html, a caret button toggles the
menu, desktop opens on hover (pointer devices) or click, Escape / outside click / focus-out closes it, and on
mobile the panel opens under the wrapped nav. nav() in build.py leaves a token that write() swaps for the menu,
so the 404 page prefix is applied the same way as for the Games menu."""
import re

TOKEN_RE = re.compile(r"<!--EV:([^|]*)\|([^>]*?)-->")

# (href, label, small note, live?)
LINKS = [
    ("roblox-giftsplosion-2026.html", "Giftsplosion 2026", "Roblox holiday event, Dec 17\u201331", True),
    ("roblox-items.html?status=event", "Giftsplosion Event Items", "All 32 free event items", False),
    ("fisch-fischmas-3-update.html", "Fisch Fischmas 3 Update", "North Pole, event rods and quests", False),
    ("adopt-me-christmas-update-2026.html", "Adopt Me Christmas Update", "Christmas 2026 pets and items", False),
    ("roblox-christmas-event-2026-leak.html", "Christmas Event 2026", "What was official and what was a leak", False),
]
ALL = ("tag-events.html", "All Events Hub")

EVENT_PAGES = {h.split("?")[0] for h, *_ in LINKS} | {ALL[0], "roblox-hollow-event-guide.html", "steal-an-egg-candy-corn.html",
               "steal-an-egg-phantom-express-ticket.html", "sols-rng-ado-event-guide.html", "fisch-events.html"}


def render(active, prefix, esc):
    cur_all = ' aria-current="page"' if active == ALL[0] else ""
    label_cur = " is-current" if active in EVENT_PAGES else ""
    lis = []
    for href, label, note, live in LINKS:
        cur = ' aria-current="page"' if href == active else ""
        cls = "ev-i ev-live" if live else "ev-i"
        tag = '<span class="ev-tag">Live now</span>' if live else ""
        lis.append(f'<li><a class="{cls}" href="{prefix}{href}"{cur}><span class="ev-n">{esc(label)}{tag}</span>'
                   f'<span class="ev-d">{esc(note)}</span></a></li>')
    return (f'<li class="nav-dd nav-events"><div class="nav-dd-label{label_cur}">'
            f'<a class="nav-dd-link" href="{prefix}{ALL[0]}"{cur_all}>Events</a>'
            '<button type="button" class="nav-dd-btn" aria-expanded="false" aria-controls="nav-events-menu" aria-haspopup="true" aria-label="Events menu"><span class="caret" aria-hidden="true"></span></button></div>'
            f'<div id="nav-events-menu" class="ev-panel"><div class="ev-in"><p class="ev-h">Roblox events</p>'
            f'<ul class="ev-list">{"".join(lis)}</ul>'
            f'<a class="ev-all" href="{prefix}{ALL[0]}">{ALL[1]} <span aria-hidden="true">\u2192</span></a></div></div></li>')


def fill(html_text):
    return TOKEN_RE.sub(lambda m: render(m.group(2), m.group(1), lambda s: s.replace("&", "&amp;").replace('"', "&quot;")), html_text)


CSS = r"""
/* ===== Events dropdown (eventsnavlib.py) ===== */
.ev-panel{display:none;position:absolute;z-index:9;left:0;right:0;top:100%;padding-top:6px}
.nav-events.is-open>.ev-panel{display:block}
.ev-in{background:var(--card);border:1px solid var(--hl2);border-radius:14px;box-shadow:0 18px 50px rgba(0,0,0,.55);padding:6px 8px 8px}
.ev-h{margin:6px 8px 4px;font-size:.72rem;font-weight:600;color:var(--mut)}
nav.main .ev-list{list-style:none;margin:0;padding:0;display:grid;gap:2px}
nav.main a.ev-i{display:flex;flex-direction:column;align-items:flex-start;gap:1px;white-space:normal;padding:7px 10px;border-radius:10px;color:var(--txt);font-weight:600;font-size:.9rem;line-height:1.3;box-shadow:none}
nav.main a.ev-i:hover,nav.main a.ev-i:focus-visible{background:var(--hl2);color:#fff;box-shadow:none}
nav.main a.ev-i:focus-visible{outline:2px solid var(--acc2);outline-offset:-2px}
nav.main a.ev-i[aria-current=page]{background:var(--hl);box-shadow:inset 3px 0 0 var(--acc)}
.ev-n{display:flex;flex-wrap:wrap;align-items:center;gap:6px}
.ev-d{font-size:.76rem;font-weight:400;color:var(--mut)}
nav.main a.ev-live{border-left:3px solid #7dd3fc;border-radius:6px 10px 10px 6px}
.ev-tag{display:inline-block;padding:1px 7px;border-radius:999px;font-size:.66rem;font-weight:600;line-height:1.5;background:#7dd3fc;color:#08263a}
nav.main a.ev-all{display:flex;justify-content:space-between;align-items:center;margin-top:6px;padding:8px 10px;border-top:1px solid var(--hl);border-radius:0 0 10px 10px;color:var(--acc);font-weight:600;font-size:.86rem;white-space:normal}
nav.main a.ev-all:hover{color:#fff;background:var(--hl2);box-shadow:none}
@media(min-width:900px){
.ev-panel{left:0;right:auto;top:calc(100% + 4px);width:min(290px,calc(100vw - 32px));padding-top:8px}
}
"""

JS = r"""(function(){
var dd=document.querySelector('.nav-events');if(!dd)return;
var btn=dd.querySelector('.nav-dd-btn'),panel=dd.querySelector('.ev-panel');
var mq=window.matchMedia?window.matchMedia('(min-width:900px) and (hover:hover)'):{matches:false},t;
function set(o){btn.setAttribute('aria-expanded',o?'true':'false');dd.classList.toggle('is-open',o);}
function items(){return [].slice.call(panel.querySelectorAll('a'));}
btn.addEventListener('click',function(e){e.stopPropagation();var o=btn.getAttribute('aria-expanded')==='true';set(!o);if(!o&&e.detail===0){var a=items()[0];if(a)a.focus();}});
dd.addEventListener('mouseenter',function(){if(mq.matches){clearTimeout(t);set(true);}});
dd.addEventListener('mouseleave',function(){if(mq.matches){t=setTimeout(function(){if(!dd.contains(document.activeElement)||document.activeElement===btn)set(false);},180);}});
document.addEventListener('click',function(e){if(!dd.contains(e.target))set(false);});
dd.addEventListener('focusout',function(e){if(e.relatedTarget&&!dd.contains(e.relatedTarget))set(false);});
dd.addEventListener('keydown',function(e){
 if(e.key==='Escape'){if(btn.getAttribute('aria-expanded')==='true'){set(false);btn.focus();e.stopPropagation();}return;}
 if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return;
 var seq=items(),i=seq.indexOf(document.activeElement);
 if(btn.getAttribute('aria-expanded')!=='true'){if(e.target===btn&&e.key==='ArrowDown'){set(true);e.preventDefault();if(seq[0])seq[0].focus();}return;}
 if(i<0&&document.activeElement!==btn)return;
 e.preventDefault();var n=document.activeElement===btn?0:i+(e.key==='ArrowDown'?1:-1);
 if(n<0)n=0;if(n>=seq.length)n=seq.length-1;seq[n].focus();
});
})();
"""
