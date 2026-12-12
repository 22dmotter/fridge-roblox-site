# Roblox items hub: how to add items

All item data lives in **one file: data/items.json**. The build (python3 _build/build.py) turns it into:

| Output | Built by |
|---|---|
| roblox-item-<slug>.html, one page per item (full SEO, FAQ, sources) | _build/itempageslib.py |
| roblox-items.html, the hub: search, Free/Paid/Off sale filter, category chips, sort, Load more | _build/itemslib.py + _build/itemshublib.py |
| roblox-items-<category>.html, one page per category that has items | _build/itemshublib.py (intro copy in data/item_categories.json) |
| roblox-items-page-N.html and roblox-items-<category>-page-N.html, static pages 2+ | _build/itemshublib.py (only when a list is longer than PAGE_SIZE, 24) |
| assets/items-index.json (the search index) and assets/items-hub.js (the browser script) | _build/itemshublib.py |
| sitemap.xml, llms.txt, BreadcrumbList / CollectionPage / ItemList JSON-LD | _build/build.py |

_build/itemsdata.py loads and **validates** the JSON. The build stops with a list of problems if an entry breaks a rule, so bad data never reaches the site.

## Add an item (checklist)

1. **Research first.** Every fact needs 2+ independent sources (Roblox's own catalog page counts as one). If sources disagree, use the majority figure and say so in value_note; with no majority, set value_disputed: true. Leave out anything only one source gives.
2. **Save the thumbnail** as a 420x420 WebP at assets/items/roblox-item-<slug>.webp (Roblox's own thumbnail).
3. **Add one entry** to the items array in data/items.json (copy a similar item and edit it). Where it sits in the file only matters as a tie-breaker. The hub sorts newest added first by default.
4. **Write all prose in our own words** (seo.lede, about, explain, steps, tips, faq).
5. Build: python3 _build/build.py. Fix anything the validator reports.
6. **Own-words check** on the new page against saved copies of its sources:
   python3 _build/copycheck.py roblox-item-<slug>.html /path/to/saved/sources/*. No prose paragraph may score 0.30 or more.
7. Preview locally (python3 -m http.server <free port>), screenshot at 390px, and get Daniel's go before pushing main.
8. After the push to main deploys: python3 _build/indexnow.py --changed <previous sha>.

No hand edits to roblox-items.html, the category pages or the sitemap are needed. They pick up the new entry automatically, and the counts on the chips update too.

## Item schema (data/items.json)

Top level: {"schema_version": 1, "items": [ ... ]}

| Field | Type | Rule / meaning |
|---|---|---|
| slug | string | lowercase-hyphen words, unique. Page is roblox-item-<slug>.html. **Never change it after publishing** (it is the URL). |
| name | string | Display name, as Roblox shows it (shortened if the listing name is keyword-stuffed). |
| category | string | One of the ids in data/item_categories.json: hat, hair, face, clothing, bundle, animation, emote. |
| status | string | free (on sale at 0 Robux), paid (on sale for Robux), off-sale (Roblox stopped selling it, not resellable), limited (Limited / Limited U, resale only). |
| type_label | string | Short label on cards and in the infobox, e.g. "Hair accessory", "Hat (Limited)". |
| creator | string | "Roblox" or the creator/group name. |
| price_robux | int or null | Current Roblox price: 0 for free, >0 for paid, **null** for off-sale and limited. |
| price_label / badge | string | Infobox price text and the colored card badge ("Free", "R$ 300", "RAP 472K", "Off sale"). |
| status_label | string | Infobox status line, e.g. "On sale (free)", "Off sale: resale only". |
| last_price_robux / last_price_label | int / string | Off-sale items: Roblox's last listed price (last_price_label is required for off-sale). |
| rap | int | Limited only (required): Recent Average Price from Roblox's resale data, cross-checked. |
| value / value_text / value_label | int / string / string | Limited only: trading-site value (value_text overrides the number, value_label overrides "Value (Rolimons)"). |
| value_disputed | bool | true shows the value in amber (#fbbf24) with a Disputed tag. |
| value_note | string | Limited only (required): where RAP/value came from, on which date, and any disagreement. |
| released / offsale_date | string or null | YYYY, YYYY-MM or YYYY-MM-DD (data only today, ready for "release date" sorting). |
| catalog | object | {"id": int, "type": "Asset" or "Bundle", "url": "https://www.roblox.com/catalog/..."} |
| image | string | Must be assets/items/roblox-item-<slug>.webp and the file must exist. |
| seo | object | title (<60 chars, unique), description (140-160 chars, unique site-wide, ends with a call to action), h1, lede. |
| infobox_rows | [[label, value]] | Extra infobox rows (Item ID, Released, Includes, Chat command, ...). |
| about / explain / tips | [string] | Paragraphs and tips (own words). explain is optional; Limiteds get a standard RAP explainer automatically. |
| steps | [[bold lead, text]] | How-to-get steps. |
| faq | [[question, answer]] | Becomes the FAQ section and FAQPage JSON-LD. |
| sources | [{title, url, used_for}] | At least 2. Shown on the page. |
| added | ISO datetime with offset | First published, e.g. 2026-12-12T09:20:00-05:00 (America/New_York). Drives "Newest added". |
| last_verified | YYYY-MM-DD | Date the price/status was checked. Shown as "Price checked ..." and used as sitemap lastmod. |
| modified | ISO datetime with offset | dateModified for the item page. Bump it whenever the entry changes. |

**Re-checking prices:** update price_robux/price_label/badge (or rap/value/value_note), set last_verified to today and modified to now (with -05:00), rebuild.

## Categories (data/item_categories.json)

Each category has id, slug (roblox-items-<name>.html), label, singular, kicker, title, description, h1, intro (paragraphs, own words), sources (2+) and published (ISO datetime with offset).

* A category page is only built when at least one item uses it.
* **Thin-content rule:** if the intro is under 250 words, the page is built with noindex,follow and left out of the sitemap. The build log prints each category's word count.
* To add a category (for example accessory for back, neck or waist items): add the object with a 250+ word own-words intro and its sources, run copycheck on the built page, then use the id in items.

## How browsing works

* **Without JavaScript (crawlers):** every list page is plain HTML. Cards are in default order (newest added first), PAGE_SIZE (24) per page, with a numbered pager to roblox-items-page-2.html and so on. Pages 2+ are noindex,follow and not in the sitemap, so they pass link equity to item pages without adding thin pages to the index. Every item is also linked from its category page and listed in the sitemap.
* **With JavaScript:** assets/items-hub.js loads assets/items-index.json once (it holds every item, versioned with ?v=hash), then:
  * search matches every word against name, type, category, creator and slug;
  * the status filter is All / Free / Paid / Off sale (Off sale includes Limiteds);
  * on the hub, category chips filter in place (their href still points to the category page for crawlers);
  * sort is Newest added, Name A-Z, Price low/high (Roblox price, else RAP, else last price) or RAP high-low;
  * the counts on every chip are faceted, so they show how many items you would get with the other filters kept;
  * "Load more" adds 24 cards at a time, and the static pager is hidden;
  * the state is kept in the URL (?q=&status=&cat=&sort=), so filtered views can be shared, e.g. roblox-items.html?status=free&cat=hair.
* Stale page-N files are deleted by the build when a list gets shorter.
