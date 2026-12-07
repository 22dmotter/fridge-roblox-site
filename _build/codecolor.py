"""Color working, expired and disputed Roblox codes consistently.

Working codes and "Working"/"Active" labels are green; expired and no-working-codes
labels are red; disputed or unverified codes are amber. Builders can wrap a code
with code_tag(), and colorize() walks finished HTML so every codes page, the codes
hub, wiki pages that list codes, and future pages pick up the colors automatically.
"""
import html as _html
import re

ON = "on"
OFF = "off"
MAYBE = "maybe"

# Section ids used across the codes templates (and a few hand-written pages).
_SECTION = {
    "active": ON,
    "expired": OFF,
    "disputed": MAYBE,
    "unverified": MAYBE,
    "unconfirmed": MAYBE,
}

_CODE = re.compile(r"<code(\s[^>]*)?>(.*?)</code>", re.S)
_H2 = re.compile(r"<h2\b[^>]*>.*?</h2>", re.S)
_H2_ID = re.compile(r"""\bid=["']([^"']+)["']""")
_HAS_STATUS = re.compile(r"\b(?:code|status)-(?:on|off|maybe)\b")
_TD = re.compile(r"<td\b([^>]*)>(.*?)</td>", re.S)
_TAG = re.compile(r"<[^>]+>")

# Exact status-cell labels, plus a leading "Expired ..." label.
_EXACT_ON = re.compile(r"^(Working|Active|New|Confirmed working)$", re.I)
_EXACT_OFF = re.compile(r"^(Expired|Not working|Inactive|Invalid)$", re.I)
_LEAD_OFF = re.compile(r"^(Expired)\b", re.I)
# "None" alone is too common in unrelated tables (ore drops, shader lists).
# Only phrases that clearly mean no working codes.
_NO_CODES_CELL = re.compile(
    r"^(None confirmed(?:\.)?|"
    r"None\.\s+.*\bcode system\b.*|"
    r"No (?:active |working |confirmed )?codes\b.*|"
    r"No code system\b.*|"
    r".*\bno code(?: redemption)? system\b.*|"
    r"0 confirmed right now)$",
    re.I | re.S,
)
_TABLE = re.compile(r"<table\b[^>]*>.*?</table>", re.S)
_CODE_TABLE = re.compile(r"<th\b[^>]*>\s*Code\s*</th>", re.I)


def code_tag(code, status):
    """Return a <code> element for a working, expired or disputed code."""
    if status not in (ON, OFF, MAYBE):
        raise ValueError(f"unknown code status: {status}")
    return f'<code class="code-{status}">{code}</code>'


def status_label(text, status):
    if status not in (ON, OFF, MAYBE):
        raise ValueError(f"unknown code status: {status}")
    return f'<span class="status-{status}">{text}</span>'


def _plain(s):
    return _html.unescape(_TAG.sub("", s)).strip()


def _add_code_class(attrs, inner, status):
    attrs = attrs or ""
    if _HAS_STATUS.search(attrs):
        return f"<code{attrs}>{inner}</code>"
    m = re.search(r'\bclass="([^"]*)"', attrs)
    if m:
        attrs = attrs[:m.start(1)] + m.group(1) + f" code-{status}" + attrs[m.end(1):]
    else:
        attrs = f' class="code-{status}"' + attrs
    return f"<code{attrs}>{inner}</code>"


def _section_ranges(html):
    """Return (start, end, status) for content after each classified h2, until the next h2."""
    ranges = []
    h2s = list(_H2.finditer(html))
    for i, m in enumerate(h2s):
        mid = _H2_ID.search(m.group(0))
        if not mid:
            continue
        status = _SECTION.get(mid.group(1))
        if not status:
            continue
        start = m.end()
        end = h2s[i + 1].start() if i + 1 < len(h2s) else len(html)
        ranges.append((start, end, status))
    return ranges


def _section_at(pos, ranges):
    for start, end, status in ranges:
        if start <= pos < end:
            return status
    return None


def _section_map(html):
    """Map each promo-code string to on/off/maybe from the page's named sections."""
    found = {}
    for start, end, status in _section_ranges(html):
        for m in _CODE.finditer(html, start, end):
            text = _plain(m.group(2))
            if not text:
                continue
            # First listing wins so a disputed table keeps amber even if the
            # same string later appears in an expired list on the same page.
            found.setdefault(text, status)
            found.setdefault(text.casefold(), status)
    return found


def _status_for_code(attrs, inner, prefix, lookup, section_status):
    if _HAS_STATUS.search(attrs or ""):
        return None  # already classified
    # Codes hub chips: the wrapping span carries the status.
    wrap = prefix[-120:]
    if re.search(r'class="[^"]*\bcx-code\b[^"]*\bis-old\b', wrap) or re.search(r'class="[^"]*\bis-old\b[^"]*\bcx-code\b', wrap):
        return OFF
    if re.search(r'class="[^"]*\bcx-code\b', wrap):
        return ON
    # In a named section, the heading wins over the cross-page lookup
    # (a disputed code listed again under Expired should be red there).
    if section_status:
        return section_status
    text = _plain(inner)
    if text in lookup:
        return lookup[text]
    folded = text.casefold()
    if folded in lookup:
        return lookup[folded]
    return None


def _color_codes(html, lookup):
    ranges = _section_ranges(html)
    out = []
    last = 0
    for m in _CODE.finditer(html):
        prefix = html[max(0, m.start() - 160):m.start()]
        status = _status_for_code(m.group(1), m.group(2), prefix, lookup, _section_at(m.start(), ranges))
        if status is None:
            continue
        out.append(html[last:m.start()])
        out.append(_add_code_class(m.group(1), m.group(2), status))
        last = m.end()
    out.append(html[last:])
    return "".join(out)


def _wrap_status_cell(attrs, inner):
    if _HAS_STATUS.search(inner) or _HAS_STATUS.search(attrs or ""):
        return None
    text = _plain(inner)
    if not text:
        return None
    if _EXACT_ON.match(text):
        return f"<td{attrs}>{status_label(inner, ON)}</td>" if "<" not in inner else f"<td{attrs}>{_wrap_plain_label(inner, text, ON)}</td>"
    if _EXACT_OFF.match(text):
        return f"<td{attrs}>{_wrap_plain_label(inner, text, OFF)}</td>"
    lead = _LEAD_OFF.match(text)
    if lead:
        return f"<td{attrs}>{_wrap_leading(inner, lead.group(1), OFF)}</td>"
    if _NO_CODES_CELL.match(re.sub(r"\s+", " ", text)):
        return f"<td{attrs}>{_wrap_plain_label(inner, text, OFF)}</td>"
    return None


def _wrap_plain_label(inner, plain, status):
    """Wrap the visible label in inner HTML, keeping surrounding tags like <em>."""
    # Prefer wrapping just the text node that contains the label.
    idx = inner.find(plain)
    if idx != -1 and "<" not in inner[idx:idx + len(plain)]:
        return inner[:idx] + status_label(plain, status) + inner[idx + len(plain):]
    # Case-insensitive locate of the plain text inside a single text node.
    low_inner, low_plain = inner, plain
    # Walk text nodes.
    parts = re.split(r"(<[^>]+>)", inner)
    for i, p in enumerate(parts):
        if p.startswith("<"):
            continue
        m = re.search(re.escape(plain), p, re.I)
        if m:
            parts[i] = p[:m.start()] + status_label(p[m.start():m.end()], status) + p[m.end():]
            return "".join(parts)
    return status_label(inner, status)


def _wrap_leading(inner, word, status):
    parts = re.split(r"(<[^>]+>)", inner)
    for i, p in enumerate(parts):
        if p.startswith("<"):
            continue
        m = re.match(r"(\s*)(" + re.escape(word) + r")\b", p, re.I)
        if m:
            parts[i] = p[:m.start(2)] + status_label(m.group(2), status) + p[m.end(2):]
            return "".join(parts)
    return status_label(word, status) + inner[len(word):] if inner.lower().startswith(word.lower()) else inner


def _color_status_cells(html):
    """Wrap Working/Expired/no-codes labels, but only inside tables that have a Code column."""
    out = []
    last = 0
    for tbl in _TABLE.finditer(html):
        chunk = tbl.group(0)
        if not _CODE_TABLE.search(chunk):
            continue
        colored = _color_status_cells_in(chunk)
        if colored == chunk:
            continue
        out.append(html[last:tbl.start()])
        out.append(colored)
        last = tbl.end()
    out.append(html[last:])
    return "".join(out)


def _color_status_cells_in(html):
    out = []
    last = 0
    for m in _TD.finditer(html):
        repl = _wrap_status_cell(m.group(1), m.group(2))
        if not repl:
            continue
        out.append(html[last:m.start()])
        out.append(repl)
        last = m.end()
    out.append(html[last:])
    return "".join(out)


def colorize(html):
    """Add code-on/off/maybe and status labels to a finished page body. Idempotent."""
    if not html:
        return html
    if "<code" not in html and "<td" not in html:
        return html
    lookup = _section_map(html)
    html = _color_codes(html, lookup)
    html = _color_status_cells(html)
    return html
