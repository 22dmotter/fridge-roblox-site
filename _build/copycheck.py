#!/usr/bin/env python3
"""Own-words (copy) check: compare each text block of a built page with saved copies of its sources.

Usage:
  python3 _build/copycheck.py PAGE.html SOURCE [SOURCE ...] [--content-start MARK] [--content-end MARK]
                              [--content-selector-class CLASS] [--threshold 0.30] [--show 0.20] [--json OUT]
  python3 _build/copycheck.py --selftest

Blocks are paragraphs, list items, cards, headings, table cells and table rows inside the page's main
content (site header, breadcrumb and footer are skipped). Sources may be HTML, markdown or plain text;
HTML is stripped to visible text.

Scores (0..1):
  5gram-cov     share of the block's word 5-grams (after light normalisation) that also occur in the source
  difflib-word  best word-level difflib SequenceMatcher ratio between the block and any source sentence
                that is at least half as long as the block (a tiny source sentence such as "0 Robux" otherwise
                scores 1.0 against a short block)

  row-5gram     the same 5-gram coverage for a whole table row (cells joined)
  comb-5gram    the same for two neighbouring blocks joined, to catch wording split by a line break

The reported score is 5gram-cov, the share of the block's word 5-grams found in any source. Blocks at or
above --threshold are flagged. difflib-word is printed for information only: with Roblox vocabulary shared by
every source it runs high on short, unrelated sentences, so it is not used for the flag. Blocks shorter than
5 words have no 5-grams and are marked n/a.

Limits: it measures wording, not ideas. A low score does not prove a block follows no source's sentence
structure, so read the pairs it prints for blocks above --show, and judge structure by eye."""
import argparse, difflib, html, json, os, re, sys
from html.parser import HTMLParser


def norm_words(t):
    t = t.lower().replace("\u2019", "'").replace("\u2018", "'")
    t = re.sub(r"[^a-z0-9' ]+", " ", t)
    return t.split()


def ngrams(words, n=5):
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


class BlockParser(HTMLParser):
    BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "figcaption", "dd", "dt"}
    SKIP = {"script", "style", "noscript", "svg", "template"}
    DROP_TAGS = {"header", "footer", "nav"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.rows = [], []
        self.stack, self.skip, self.drop, self.row, self.cur = [], 0, 0, None, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self.skip += 1
        if tag in self.DROP_TAGS or a.get("aria-label") == "Breadcrumb" or "crumbs" in (a.get("class") or ""):
            self.drop += 1
            self.stack.append(("drop", tag))
        if tag == "tr":
            self.row = []
        if tag in self.BLOCK:
            self._close()
            self.cur = {"tag": tag, "cls": a.get("class") or "", "text": ""}
        elif tag == "br" and self.cur is not None:
            self.cur["text"] += " "

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            self._close()
        if tag == "tr" and self.row is not None:
            if self.row:
                self.rows.append(" ".join(self.row))
            self.row = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][1] == tag and self.stack[i][0] == "drop":
                self.drop -= 1
                del self.stack[i]
                break

    def handle_data(self, data):
        if self.skip or self.cur is None:
            return
        self.cur["text"] += data

    def _close(self):
        if self.cur is not None:
            t = re.sub(r"\s+", " ", self.cur["text"]).strip()
            if t and not self.drop:
                self.blocks.append((self.cur["tag"], t))
                if self.cur["tag"] in ("td", "th") and self.row is not None:
                    self.row.append(t)
            self.cur = None


def slice_content(s, start, end):
    if start:
        i = s.find(start)
        if i >= 0:
            s = s[i:]
    if end:
        j = s.find(end)
        if j >= 0:
            s = s[:j]
    return s


def page_blocks(path, start='<main', end='</main>'):
    s = open(path, encoding="utf-8").read()
    p = BlockParser()
    p.feed(slice_content(s, start, end))
    p._close()
    out, seen = [], set()
    for kind, t in p.blocks + [("tr", r) for r in p.rows]:
        if (kind, t) not in seen:
            seen.add((kind, t))
            out.append((kind, t))
    # neighbouring blocks joined (in document order, without the synthetic rows)
    seq = [t for k, t in p.blocks]
    pairs = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]
    return out, pairs


def to_text(path):
    s = open(path, encoding="utf-8", errors="replace").read()
    if re.search(r"<(html|body|div|p|article)\b", s, re.I):
        s = re.sub(r"<(script|style|noscript|svg)\b.*?</\1>", " ", s, flags=re.S | re.I)
        s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    else:
        s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)            # markdown images
        s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)          # markdown links
        s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def sentences(text):
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+|\s*\|\s*", text) if len(x.strip()) > 2]


def cov(block, src_grams, n=5):
    bw = norm_words(block)
    if len(bw) < n:
        return 0.0, []
    g = [" ".join(bw[i:i + n]) for i in range(len(bw) - n + 1)]
    hit = [x for x in g if x in src_grams]
    return len(hit) / len(g), hit


def best_difflib(block, sents):
    bw = norm_words(block)
    best, who = 0.0, ""
    for s in sents:
        sw = norm_words(s)
        if len(sw) * 2 < len(bw):
            continue
        r = difflib.SequenceMatcher(None, bw, sw, autojunk=False).ratio()
        if r > best:
            best, who = r, s
    return best, who


def check(page, sources, start='<main', end='</main>'):
    blocks, pairs = page_blocks(page, start, end)
    srcs = {os.path.basename(p): to_text(p) for p in sources}
    prep = {k: (ngrams(norm_words(v)), sentences(v)) for k, v in srcs.items()}
    res = []
    for kind, t in blocks:
        row = {"kind": kind, "text": t, "per_source": {}}
        for name, (grams, sents) in prep.items():
            c, hit = cov(t, grams)
            d, sent = best_difflib(t, sents)
            row["per_source"][name] = {"5gram-cov": round(c, 3), "difflib-word": round(d, 3),
                                       "shared_5grams": hit, "best_source_sentence": sent}
        row["short"] = len(norm_words(t)) < 5
        row["score"] = round(max(v["5gram-cov"] for v in row["per_source"].values()), 3)
        row["worst_source"] = max(row["per_source"], key=lambda n: row["per_source"][n]["5gram-cov"])
        res.append(row)
    # neighbour pairs (split wording)
    pair_res = []
    for a, b in pairs:
        t = a + " " + b
        best, who = 0.0, ""
        for name, (grams, sents) in prep.items():
            c, _ = cov(t, grams)
            if c > best:
                best, who = c, name
        pair_res.append({"text": t, "comb-5gram": round(best, 3), "source": who})
    return res, pair_res


def selftest():
    src = "The Marketplace is where you can go to buy most of the awesome clothes and items that you can use to customize your avatar."
    copy = "The Marketplace is where you can go to buy most of the awesome clothes and items that you can use to customize your avatar"
    own = "You buy hats and clothes for your avatar in Roblox's store, which is called the Marketplace."
    g = ngrams(norm_words(src))
    c1, _ = cov(copy, g)
    c2, _ = cov(own, g)
    d1, _ = best_difflib(copy, [src])
    assert c1 == 1.0 and d1 > 0.95 and c2 == 0.0, (c1, c2, d1)
    print("selftest ok: copied block", round(c1, 3), "/ own-words block", round(c2, 3))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", nargs="?")
    ap.add_argument("sources", nargs="*")
    ap.add_argument("--content-start", default="<main")
    ap.add_argument("--content-end", default="</main>")
    ap.add_argument("--threshold", type=float, default=0.30)
    ap.add_argument("--show", type=float, default=0.0, help="print source sentence for blocks at or above this score")
    ap.add_argument("--json")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return 0
    if not a.page or not a.sources:
        ap.error("need PAGE and at least one SOURCE")
    res, pairs = check(a.page, a.sources, a.content_start, a.content_end)
    flagged = 0
    print(f"{'score':>6}  {'kind':5}  block  [worst source]")
    for i, r in enumerate(res, 1):
        flag = (not r["short"]) and r["score"] >= a.threshold
        if flag:
            flagged += 1
        sc = "   n/a" if r["short"] else f"{r['score']:6.3f}"
        wd = max(r["per_source"].values(), key=lambda v: v["difflib-word"])
        print(f"{sc}  {r['kind']:5}  {i:2}. {r['text'][:150]}  [5g: {r['worst_source']}; difflib-word {wd['difflib-word']:.3f}]{' FLAG' if flag else ''}")
        if r["score"] >= a.show and r["score"] > 0:
            w = r["per_source"][r["worst_source"]]
            print(f"         shared 5-grams: {w['shared_5grams'][:4]}")
    print("\nNeighbouring block pairs with 5-gram coverage >= %.2f:" % max(a.show, 0.1))
    for p in pairs:
        if p["comb-5gram"] >= max(a.show, 0.1):
            print(f"  {p['comb-5gram']:.3f}  {p['text'][:200]}  [{p['source']}]")
    print(f"\nblocks: {len(res)}  flagged (>= {a.threshold}): {flagged}  max score: {max(r['score'] for r in res):.3f}")
    if a.json:
        json.dump({"blocks": res, "pairs": pairs}, open(a.json, "w"), indent=1)
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
