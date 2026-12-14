"""Original Privacy, Terms, Contact and expanded About copy for Roblox Guides."""
YT = "https://www.youtube.com/@Fridgetherealone"
SUB = YT + "?sub_confirmation=1"
PARTNER = "https://policies.google.com/technologies/partner-sites"
ADS = "https://www.google.com/settings/ads"
ABOUTADS = "https://www.aboutads.info"
YOC = "https://www.youronlinechoices.eu/"
EFFECTIVE = "November 12, 2026"
EFFECTIVE_ISO = "2026-11-12"
PRIVACY_UPDATED = "December 13, 2026"
PRIVACY_UPDATED_ISO = "2026-12-13"
PRIVACY_UPDATED_TS = "2026-12-13T23:30:00-05:00"
GCOOKIES = "https://policies.google.com/technologies/cookies"
TRUST_UPDATED = "December 12, 2026"
TRUST_UPDATED_ISO = "2026-12-12"
TRUST_UPDATED_TS = "2026-12-12T23:55:00-05:00"

EMAIL = "blazingblox49@gmail.com"
def email_link(text=None):
    """Working mailto with numeric HTML entities to slow naive scrapers."""
    enc = "".join(f"&#{ord(c)};" for c in EMAIL)
    return f'<a href="mailto:{enc}">{text if text is not None else enc}</a>'


def privacy_body():
    return f"""<div class="wrap">{{CRUMBS}}
<article class="post">
<h1>Privacy Policy</h1>
<p class="updated"><strong>Effective date:</strong> <time datetime="{EFFECTIVE_ISO}">{EFFECTIVE}</time> · <strong>Last updated:</strong> <time datetime="{PRIVACY_UPDATED_ISO}">{PRIVACY_UPDATED}</time></p>
<p class="lead">This Privacy Policy explains who operates Roblox Guides, what information is collected when you visit <a href="index.html">robloxguides.org</a>, how advertising and embedded videos may use cookies, and what choices you have. Please read it carefully.</p>

<h2 id="who">Who we are</h2>
<p>Roblox Guides is an independent informational website about Roblox codes, game guides, events and tips. It is the written companion to the Fridge YouTube channel (<a href="{YT}" rel="noopener" target="_blank">@Fridgetherealone</a>) and is operated by Fridge. The site is not affiliated with, endorsed by, or sponsored by Roblox Corporation or any game developer. “Roblox” and related marks belong to their owners.</p>
<p>For how to reach us, see the <a href="contact.html">Contact</a> page. There is no account system on this site.</p>

<h2 id="collect">What this site collects</h2>
<p>Roblox Guides itself does not ask you to create an account, does not run a comment form, and does not include a contact or newsletter form that collects your name or email. We do not sell products through a checkout on this site.</p>
<h3>Server logs</h3>
<p>Like most websites, the hosting server may automatically record technical data when your browser requests a page. That typically includes your IP address, the date and time of the request, the page or file requested, the referring URL if your browser sends one, and your browser or device user-agent. These logs are used to operate and secure the site, diagnose errors, and understand aggregate traffic. We do not use server logs to build a marketing profile of you. Retention is controlled by the hosting environment and is limited to what is needed for those purposes.</p>
<h3>Analytics</h3>
<p>This site uses Google Analytics through a Google tag (container ID GTM-54BMLPB9). The tag collects usage data such as pages viewed, device and browser information, approximate location, and the referring site, using cookies or similar identifiers. Google may also process this information as described in <a href="{PARTNER}" rel="noopener" target="_blank">How Google uses information from sites or apps that use our services</a>. You can opt out of Google Analytics in some browsers with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">Google Analytics opt-out browser add-on</a>. This site does not include a Facebook, TikTok or similar tracking pixel.</p>
<h3>YouTube embeds</h3>
<p>Many guides can include Fridge videos or YouTube Shorts. Full-length videos on this site use a click-to-play thumbnail and, when you choose to play them, load from YouTube’s privacy-enhanced domain (<code>youtube-nocookie.com</code>). Shorts, when a matching video exists, also use <code>youtube-nocookie.com</code> iframes. We do not load a YouTube player until you click a full video, except where a Short is actually published on the page.</p>
<p>Even in privacy-enhanced mode, Google or YouTube may still set or read cookies or similar identifiers, collect your IP address, and receive the page URL, especially if you are signed in to a Google account. That processing is governed by Google’s policies, including <a href="{PARTNER}" rel="noopener" target="_blank">How Google uses information from sites or apps that use our services</a>. If you do not want that to happen, do not play the embeds and consider using browser controls described below.</p>

<h2 id="ads">Advertising, Google AdSense and cookies</h2>
<p>This site may display advertisements, including ads served by Google AdSense and its advertising partners. Pages load the Google AdSense script (publisher ID pub-6703417075646187, also listed in our <a href="ads.txt">ads.txt</a> file), so the following disclosures apply whenever Google or other third-party vendors serve ads on Roblox Guides.</p>
<p>Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this website or other websites.</p>
<p>Google's use of advertising cookies enables it and its partners to serve ads to your users based on their visit to this and/or other sites on the Internet.</p>
<p>Users may opt out of personalized advertising by visiting <a href="{ADS}" rel="noopener" target="_blank">Google Ads Settings</a>. You can also opt out of some third-party vendors’ use of cookies for personalized advertising at <a href="{ABOUTADS}" rel="noopener" target="_blank">www.aboutads.info</a> (including the DAA consumer opt-out) and, for many companies in Europe, at <a href="{YOC}" rel="noopener" target="_blank">www.youronlinechoices.eu</a>.</p>
<p>To understand how Google uses data when you use sites or apps that use Google services, please read <a href="{PARTNER}" rel="noopener" target="_blank">How Google uses information from sites or apps that use our services</a>. Google may use cookies, web beacons, IP addresses and other identifiers to serve and measure ads, limit how often you see an ad, detect fraud and abuse, and — depending on your settings and, where required, your consent — personalize ads.</p>
<p>Google can also let other ad technology companies serve ads through AdSense. When that happens, those companies may set or read their own cookies. Many of them can be opted out of at <a href="{ABOUTADS}" rel="noopener" target="_blank">www.aboutads.info</a> or <a href="{YOC}" rel="noopener" target="_blank">www.youronlinechoices.eu</a>, and Google explains the cookies it uses on its <a href="{GCOOKIES}" rel="noopener" target="_blank">How Google uses cookies</a> page.</p>
<p>The AdSense script is not loaded on this Privacy Policy, the Terms of Use, the Disclaimer, the Contact page or the error page, because those pages are not content pages.</p>
<p>We do not control the cookies that Google or other ad vendors set once ads are enabled. Those companies act as independent controllers or processors of the information they collect, according to their own policies.</p>

<h2 id="cookies">Cookies and similar technologies</h2>
<p>A cookie is a small text file stored on your device. Similar technologies include pixels, local storage and tags. This site may involve:</p>
<ul>
<li><strong>Essential or operational data</strong> such as server logs needed to deliver pages and keep the site secure.</li>
<li><strong>Google Analytics / Google tag cookies or identifiers</strong> used to measure visits, as described in the Analytics section.</li>
<li><strong>YouTube / Google cookies or identifiers</strong> if you play an embedded video, as described above.</li>
<li><strong>Advertising cookies</strong> if and when Google AdSense or other ad vendors run on the site, as described in the advertising section.</li>
</ul>
<p>You can usually delete or block cookies in your browser settings. Blocking cookies may affect embeds or, later, how ads are shown (for example, you may still see ads that are less relevant). Browser “Do Not Track” signals are not consistently honored across the industry; this site does not currently respond to DNT as a separate control.</p>
<p><strong>EEA, United Kingdom and Switzerland:</strong> Google’s EU User Consent Policy asks publishers to get valid consent, where the law requires it, before cookies or local storage are used and before personal data is collected, shared or used to personalize ads. Visitors in those regions should be asked through a Google-certified consent management platform (CMP). Until that consent message is switched on, every page tells Google’s tags to start with storage turned off for visitors in the EEA, the UK and Switzerland (Google Consent Mode, with ad_storage, ad_user_data, ad_personalization and analytics_storage set to “denied”). In that state Google Analytics does not set its cookies for those visitors, and ads that Google shows there are not personalized. We do not use a homemade cookie banner, because it would not meet Google’s requirements.</p>

<h2 id="children">Children’s privacy (COPPA)</h2>
<p>Roblox Guides publishes general-audience information about a popular game platform. The site is <strong>not directed to children under 13</strong>, and we do not knowingly collect personal information from children under 13. We do not ask visitors for a date of birth, and we do not operate accounts, comments or profiles on this website.</p>
<p>We know that many Roblox players are young, and that a parent or guardian may visit these pages with a child. If you believe a child under 13 has provided personal information to us through this site, please contact us as described on the <a href="contact.html">Contact</a> page and we will delete it if we have it.</p>
<p>Advertising products have special rules for child-directed content. The operator will review Google’s child-directed treatment settings in AdSense and apply the tag that honestly matches this site. Visitors and parents should not treat this website as a service designed for young children.</p>

<h2 id="gdpr">Rights in the European Economic Area and United Kingdom</h2>
<p>If the GDPR or UK GDPR applies to you, you may have rights to request access to personal data we hold about you, to correct it, to delete it, to restrict or object to certain processing, and to data portability, subject to legal limits. Where processing is based on consent, you may withdraw consent at any time, without affecting earlier lawful processing. You may also lodge a complaint with your local data protection authority (for example, a European supervisory authority or the UK Information Commissioner’s Office).</p>
<p>Our legal bases, when those laws apply, include: operating the site and keeping it secure (legitimate interests, and where applicable our need to provide the website); complying with law; and, once a certified CMP and ads are in use, consent for advertising cookies and ads personalization where consent is required. Because this site does not run its own user accounts, we may only be able to identify you from information you include in a request (for example, an IP address and a date of a visit). To make a GDPR or UK GDPR request, email {email_link()} or use the <a href="contact.html">Contact</a> page.</p>

<h2 id="ccpa">California, other US state privacy rights, and “Do Not Sell or Share”</h2>
<p>If you are a resident of California or of another US state that has a consumer privacy law (including, where applicable, the CCPA/CPRA and similar state statutes), you may have the right to request that we disclose the personal information we have collected about you, to request deletion or correction, to opt out of the “sale” or “sharing” of personal information (including sharing for cross-context behavioral advertising), and to not be discriminated against for exercising those rights. You may also have the right to use an authorized agent, subject to verification.</p>
<p>We do not sell personal information for money. If Google AdSense or similar advertising is enabled, some uses of cookies or identifiers for personalized ads may be treated as “sharing” or targeted advertising under those laws. When ads are live, we intend to offer required opt-out tools, including through Google’s Privacy &amp; messaging / US state messages where available, and through the opt-out links in the advertising section above. To make a request, email {email_link()} or use the <a href="contact.html">Contact</a> page. We will take reasonable steps to verify a request and will describe if we cannot complete it.</p>
<p>This site does not currently have a first-party cookie banner or a “Do Not Sell or Share” link of its own, because we are not yet running a certified advertising consent or opt-out interface and we do not collect account data. That will be updated when ads and a compliant messaging tool are enabled.</p>

<h2 id="links">External links and third parties</h2>
<p>Guides may link to official Roblox help pages, YouTube, game-related resources, and other independent sites (including third-party tool sites such as ExoPanda). Those links are not sponsored unless a page clearly says so. We are not responsible for the privacy practices of websites we do not operate. Their policies apply when you leave Roblox Guides.</p>

<h2 id="changes">Changes to this policy</h2>
<p>We may update this Privacy Policy when the site, our hosting, advertising, or the law changes. The “Last updated” date at the top will change when we do. The revised policy applies from that date. We encourage you to review this page periodically.</p>

<h2 id="contact">How to contact us</h2>
<p>Questions about this policy, cookies, ads, or a privacy rights request can be sent to {email_link()}, the public site email listed on our <a href="contact.html">Contact</a> page. You can also reach the Fridge YouTube channel at <a href="{YT}" rel="noopener" target="_blank">@Fridgetherealone</a>. Please do not send passwords, Roblox cookies, or other account secrets in a public comment or unsolicited attachment.</p>
<p>See also our <a href="terms.html">Terms of Use</a> and <a href="about.html">About</a> page.</p>
</article></div>"""

def terms_body():
    return f"""<div class="wrap">{{CRUMBS}}
<article class="post">
<h1>Terms of Use</h1>
<p class="updated"><strong>Effective date:</strong> <time datetime="{EFFECTIVE_ISO}">{EFFECTIVE}</time> · <strong>Last updated:</strong> <time datetime="{TRUST_UPDATED_ISO}">{TRUST_UPDATED}</time></p>
<p class="lead">These Terms of Use govern your use of Roblox Guides at robloxguides.org (the “Site”). By using the Site, you agree to these terms. If you do not agree, please do not use the Site.</p>

<h2 id="who">The Site and the operator</h2>
<p>Roblox Guides is an independent informational website operated by Fridge. It accompanies the Fridge YouTube channel (<a href="{YT}" rel="noopener" target="_blank">@Fridgetherealone</a>). The Site is not affiliated with, endorsed by, or sponsored by Roblox Corporation or any game developer. Game names, logos and assets belong to their owners.</p>

<h2 id="informational">Informational use only</h2>
<p>Content on the Site is for general information. Roblox games, codes, events, menus and rules change often. We work to keep guides accurate, but we do not warrant that every page is complete, current or error-free. You use the Site and any information on it at your own risk. Nothing on the Site is legal, security or account-recovery advice, and nothing here is an official statement from Roblox or a game studio.</p>

<h2 id="editorial">Editorial standards</h2>
<p>Our editorial approach is described in the <a href="editorial-policy.html">editorial and corrections policy</a> and on the <a href="about.html">About</a> page. A Roblox code is listed as working only when we can find at least two agreeing sources or an official channel; we do not invent codes, leaks, items or dates; expired or disputed codes are labeled; and when a game has no code system, we say so. Visible “Last updated” dates appear on guides. You should still re-check official sources before relying on a code or event detail.</p>

<h2 id="conduct">Acceptable use</h2>
<p>You may browse and share links to our pages for lawful, personal purposes. You may not: attempt to disrupt or overload the Site; scrape the Site in a way that impairs it; misrepresent yourself as us; use our content to build a competing copy without permission; or use the Site to commit fraud, harassment, or any violation of law or of Roblox’s own terms. Automated access that harms the service is not allowed.</p>

<h2 id="ip">Intellectual property</h2>
<p>Original writing, layout and original graphics on the Site are provided by the operator for display on Roblox Guides. You may not copy substantial parts of a guide for publication elsewhere without permission, except as allowed by applicable law (such as fair use). Roblox, YouTube and other third-party names remain their owners’ property. Video embeds remain subject to YouTube’s terms.</p>

<h2 id="third">Third-party links, tools and advertising</h2>
<p>The Site may link to official help articles, YouTube, and third-party websites or tools. Links are for context. They are not an endorsement, and they are not sponsored unless a page clearly says otherwise. In particular, links to third-party software such as ExoPanda are provided so readers can see what those sites themselves list; Fridge and Roblox Guides are not affiliated with those vendors and do not warrant their safety or their compliance with Roblox’s rules.</p>
<p>The Site may display advertisements, including ads from Google AdSense, once the operator is approved to show them. Ads are labeled as advertising or sponsored as required. You should not click ads as a way to “support” us, and you should not click ads that you do not intend to visit. Our <a href="privacy-policy.html">Privacy Policy</a> explains advertising cookies and your opt-out choices.</p>

<h2 id="macros">Macros, automation and unofficial software</h2>
<p>Some pages discuss macros, auto clickers, multi-account tools, launchers or graphics utilities because people search for those topics. Those pages are educational. They explain risks, official alternatives, and (where relevant) what third-party sites publicly claim. They are not permission to break the <a href="https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use" rel="noopener" target="_blank">Roblox Terms of Use</a> or a game’s rules, and they are not a promise that any tool is allowed, safe or undetectable. We do not host or distribute exploits, executors, malware or cracked software. You are responsible for how you use third-party programs and for your own Roblox account.</p>

<h2 id="disclaimer">Disclaimers and limitation of liability</h2>
<p>The Site is provided “as is” and “as available,” without warranties of any kind, whether express or implied, including implied warranties of merchantability, fitness for a particular purpose, and non-infringement, to the fullest extent permitted by law. We do not warrant that the Site will be uninterrupted, secure or free of errors.</p>
<p>To the fullest extent permitted by law, the operator will not be liable for any indirect, incidental, special, consequential or punitive damages, or for lost profits, lost data, or account loss, arising out of your use of the Site or reliance on its content, even if we have been advised of the possibility of those damages. Some places do not allow certain limitations, so some of this may not apply to you.</p>

<h2 id="changes">Changes</h2>
<p>We may change these Terms of Use or the Site at any time. The “Last updated” date will change when we revise this page. Continued use of the Site after a change means you accept the revised terms.</p>

<h2 id="contact">Contact</h2>
<p>Questions about these terms can be sent to {email_link()} or through the <a href="contact.html">Contact</a> page. Also see the <a href="privacy-policy.html">Privacy Policy</a>.</p>
</article></div>"""

def contact_body():
    return f"""<div class="wrap">{{CRUMBS}}
<article class="post">
<h1>Contact Roblox Guides</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · <strong>Last updated:</strong> <time datetime="{TRUST_UPDATED_ISO}">{TRUST_UPDATED}</time></p>
<p class="lead">The primary way to reach Roblox Guides is by email at {email_link()}. The Fridge YouTube channel is a secondary public contact method.</p>

<h2 id="email">Email (primary contact)</h2>
<p>Write to {email_link()} for questions about a guide, a correction (for example, a code that no longer works), a privacy or advertising request described in the <a href="privacy-policy.html">Privacy Policy</a>, or other feedback about this site. Tell us which page you are writing about and what you need. Please do not send your Roblox password, cookie, backup codes or other login secrets.</p>
<p><a class="btn" href="mailto:{''.join(f'&#{ord(c)};' for c in EMAIL)}">Email Roblox Guides</a></p>

<h2 id="youtube">YouTube (secondary contact)</h2>
<p>You can also reach the operator through the Fridge channel:</p>
<ul>
<li>Channel: <a href="{YT}" rel="noopener" target="_blank">youtube.com/@Fridgetherealone</a></li>
<li>Subscribe or open the channel: <a class="yt-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe on YouTube</a></li>
</ul>
<p>A comment on a relevant video or the channel’s YouTube About / inquiry options can work for general feedback. Please do not post login secrets in a public comment.</p>

<h2 id="corrections">Corrections</h2>
<p>If a code has expired, a step has changed after a game update, or a page cites a source that no longer says what we wrote, email us with the page link and what changed. We re-check the claim against the original sources, fix or label the page, and update its “Last updated” date. We do not add a code or stat from a single report; it still needs two agreeing sources or an official channel.</p>

<h2 id="what">What to contact us about</h2>
<p>Email is the best path for corrections, privacy or advertising requests, and questions about these pages. We also welcome feedback on missing games or unclear steps.</p>
<p>We cannot reset a Roblox account, restore Robux, or override a game ban. For those issues, use official Roblox Support. We also cannot provide private “undetected” tools or downloads.</p>

<h2 id="more">More about this site</h2>
<p>Learn who runs Roblox Guides on the <a href="about.html">About</a> page, and how we check codes and handle fixes in the <a href="editorial-policy.html">editorial and corrections policy</a>. Legal terms are in the <a href="terms.html">Terms of Use</a>. Cookie and advertising disclosures are in the <a href="privacy-policy.html">Privacy Policy</a>.</p>
<p><a class="btn yt-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe to Fridge on YouTube</a> <a class="btn ghost" href="about.html">About this site</a></p>
</article></div>"""

def about_body(videos_html=""):
    return f"""<div class="wrap">{{CRUMBS}}
<article class="post">
<h1>About Roblox Guides and Fridge</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · <strong>Last updated:</strong> <time datetime="{TRUST_UPDATED_ISO}">{TRUST_UPDATED}</time></p>
<p class="lead">Roblox Guides is an independent site of Roblox codes, walkthroughs, event coverage and practical tips. It is written as the companion to the Fridge YouTube channel (<a href="{YT}" rel="noopener" target="_blank">@Fridgetherealone</a>) and is operated by Fridge. It is not affiliated with Roblox Corporation or with any game developer.</p>

<h2 id="who">Who runs this site</h2>
<p>Roblox Guides is run by <strong>Fridge</strong>, the independent Roblox YouTube channel <a href="{YT}" rel="noopener" target="_blank">@Fridgetherealone</a>. Fridge has been an independent Roblox creator since August 2025 and is based in Georgia, United States. The channel grew from zero to more than 30,000 subscribers (it passed 30,000 in October 2026) and covers Roblox games such as Fisch, Scrooms, Steal an Egg, Anime Dice and The Forge.</p>
<p>The website exists so the research behind each video can be read, searched and checked without scrubbing through a video. When a guide is paired with a Fridge video, the written steps follow what the video shows and add sourced details the video does not cover. Guides carry the byline “Fridge.” Roblox Guides is the site name.</p>

<h2 id="different">What you get here that a plain list does not</h2>
<ul>
<li><strong>Footage from Fridge’s own play:</strong> 27 guides include captioned frames from Fridge’s videos, and each caption links to the moment in the video it came from.</li>
<li><strong>Videos next to the steps:</strong> where Fridge has filmed a topic, the guide has the video built in, so you can read the steps and watch them in the same place. The Forge section alone links about 80 of Fridge’s Forge videos and Shorts.</li>
<li><strong>Conflicts shown, not hidden:</strong> when two trackers disagree on a code, a price or a stat, the page says which source says what instead of quietly picking one.</li>
<li><strong>Dates you can trust:</strong> every guide shows when it was last checked, and bigger changes are logged on the <a href="site-updates.html">site updates</a> page.</li>
</ul>
{videos_html}
<h2 id="covers">What the site covers</h2>
<ul>
<li><strong>Codes:</strong> working lists for popular games, plus honest pages when a game has no code system — for example <a href="anime-dice-codes.html">Anime Dice codes</a>, <a href="huzz-valley-codes.html">Huzz Valley codes</a> and <a href="steal-an-egg-codes.html">Steal an Egg codes</a>.</li>
<li><strong>Guides:</strong> walkthroughs such as <a href="scrooms-beginners-guide.html">how to play Scrooms</a>, location guides, and Roblox help topics like voice chat, parental controls and gift cards.</li>
<li><strong>Events:</strong> confirmed event recaps and carefully labeled leak coverage, such as the <a href="roblox-hollow-event-guide.html">Roblox Hollow event</a> guide.</li>
<li><strong>Tips:</strong> practical pages on speed, lag, official FPS settings and similar topics.</li>
</ul>
<p>Some pages also discuss unofficial tools that people search for, such as macros or launchers. Those articles explain risks and official alternatives. They do not host downloads of exploits or executors, and they are not permission to break Roblox’s rules.</p>

<h2 id="editorial">How we research and date our pages</h2>
<p>A code, stat or date is published as fact only when at least two independent sources agree, or an official channel confirms it. Codes pages are rechecked and carry a visible last-checked date. When sources disagree, the page says so instead of guessing. The full rules, including how expired codes are handled and how to send a correction, are in the <a href="editorial-policy.html">editorial and corrections policy</a>.</p>

<h2 id="process">How a page is checked</h2>
<ol>
<li>Start from the official source where one exists: the Roblox game page, the game’s official wiki or the developer’s announcement channels.</li>
<li>Compare against independent trackers and outlets, and record which source says what.</li>
<li>Publish only what agrees across two sources; mark conflicts with a dash and an explanation.</li>
<li>Re-check code pages when a new Fridge video goes up, when a game updates, or when a reader reports a change through the <a href="contact.html">Contact</a> page.</li>
</ol>
<p>Thin reference pages that cannot yet meet this standard, such as individual ore entries that are mostly a stat table, are kept available for readers but marked noindex until they have enough original writing.</p>

<h2 id="corrections">Corrections</h2>
<p>Found something wrong or out of date? Email {email_link()} with the page link, or read the <a href="editorial-policy.html">corrections process</a>. We re-check the claim against the original sources before the page changes, and the “Last updated” date changes with the fix.</p>

<h2 id="ads">Ads, affiliates and independence</h2>
<p>The Site may display advertisements, including Google ads, to help support the work. Ads will be identifiable as ads. Links to third-party sites or tools (including ExoPanda) are for context and are not sponsored unless a page says otherwise. We do not accept payment to invent a “working” code or to hide a ban risk.</p>

<h2 id="watch">Watch and subscribe</h2>
<p>New videos are posted on the Fridge channel. The written guides often include a click-to-play player when a matching video exists. If a page does not have a video yet, you can still follow the written steps and subscribe for future uploads.</p>
<p><a class="btn yt-sub" href="{SUB}" rel="noopener" target="_blank">Subscribe to Fridge</a> <a class="btn ghost" href="{YT}/videos" rel="noopener" target="_blank">See all videos</a> <a class="btn ghost" href="contact.html">Contact</a> <a class="btn ghost" href="editorial-policy.html">Editorial policy</a></p>

<h2 id="disclaimer">Disclaimer</h2>
<p class="small">See the full <a href="disclaimer.html">Disclaimer</a>. In short: Fridge and Roblox Guides are independent and are not affiliated with Roblox Corporation or any game developer. Game names, logos and assets belong to their owners. Code rewards, menus and event details can change at any time. Use of unofficial third-party software is at your own risk and may violate Roblox’s Terms of Use. See the <a href="terms.html">Terms of Use</a> and <a href="privacy-policy.html">Privacy Policy</a>.</p>
</article></div>"""


def disclaimer_body():
    return f"""<div class="wrap">{{CRUMBS}}
<article class="post">
<h1>Disclaimer</h1>
<p class="updated"><strong>Last updated:</strong> <time datetime="{TRUST_UPDATED_ISO}">{TRUST_UPDATED}</time></p>
<p class="lead">Roblox Guides (robloxguides.org) is an independent fan site from the Fridge YouTube channel. Please read this disclaimer before relying on any page.</p>

<h2 id="affiliation">Not affiliated with Roblox</h2>
<p>Roblox Guides and Fridge are not affiliated with, endorsed by, sponsored by or otherwise connected to Roblox Corporation or any Roblox game developer or studio. “Roblox” and related names and logos are trademarks of Roblox Corporation. Game names, icons, artwork and screenshots belong to their respective owners and are used for identification and commentary.</p>

<h2 id="accuracy">Accuracy of codes and game information</h2>
<p>Roblox games change often. Developers can add, disable or change codes, rewards, drop rates and menus at any time and without notice. We publish a code, stat or reward only when two independent sources agree or an official channel confirms it, and every guide shows when it was last checked. Even so, information can become outdated after a page was checked. Always confirm in-game before you rely on a code or a value.</p>

<h2 id="tools">Unofficial tools, macros and automation</h2>
<p>Some pages explain macros, auto clickers, launchers or other third-party software because people search for them. Those pages are educational. Automating gameplay or using unofficial software can break the <a href="https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use" rel="noopener" target="_blank">Roblox Terms of Use</a> and a game’s own rules and can lead to bans. Many free downloads are malware. We do not host exploits or executors, and we cannot verify any vendor’s safety or “undetectable” claims. You use third-party software at your own risk.</p>

<h2 id="ads">Advertising and external links</h2>
<p>This site may show ads served by Google AdSense and its partners. Ads are not endorsements, and advertisers do not influence what we publish. Links to other websites, tools or YouTube videos are provided for context; they are not sponsored unless a page says so, and we are not responsible for third-party content. See the <a href="privacy-policy.html">Privacy Policy</a> for how ad cookies work and how to opt out.</p>

<h2 id="advice">No professional advice</h2>
<p>Nothing on this site is legal, financial, security or account-recovery advice. For account problems, purchases, bans or safety concerns, contact official Roblox Support.</p>

<h2 id="contact">Questions</h2>
<p>Email {email_link()} or see the <a href="contact.html">Contact</a> page. Related pages: <a href="about.html">About</a>, <a href="terms.html">Terms of Use</a>, <a href="privacy-policy.html">Privacy Policy</a>.</p>
</article></div>"""

def editorial_body():
    return f"""<div class="wrap">{{CRUMBS}}
<article class="post">
<h1>Editorial and Corrections Policy</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · <strong>Last updated:</strong> <time datetime="{TRUST_UPDATED_ISO}">{TRUST_UPDATED}</time></p>
<p class="lead">This page explains how Roblox Guides researches codes and guides, how often those pages are rechecked, and how a reader can ask for a fix. The short version: we would rather be accurate than first, and we do not invent codes, stats or dates.</p>

<h2 id="who">Who is responsible</h2>
<p>Fridge writes and edits Roblox Guides as the written companion to the <a href="{YT}" rel="noopener" target="_blank">Fridge YouTube channel</a>. There is no separate newsroom. If a page is wrong, the same person who published it is the person who will recheck it.</p>

<h2 id="two-sources">The two-source rule</h2>
<p>A Roblox code is listed as working, and a reward, stat or date is stated as fact, only when at least two independent sources agree, or when an official channel confirms it. Official channels include a game’s Roblox description, its official wiki, or a developer post on Discord or X.</p>
<p>Two pages from the same outlet, or a wiki’s list and that same wiki’s item entry, count as one source. A single forum post, a screenshot with no second check, or a “leaked” list is not enough to put a code in the working table.</p>

<h2 id="disputed">When sources disagree</h2>
<p>If reputable trackers or official pages conflict, the guide does not pick a winner in silence. The disputed detail is shown in its own list or marked with a dash, and the page names which sources say what. Claims that appear in only one place are left out, or filed under a clearly labeled unverified heading so a reader can try them without treating them as confirmed.</p>

<h2 id="codes">How codes are dated and retired</h2>
<p>Every codes page shows a last-checked date. After a game update, a new Fridge video, or a reader report, the list is compared again with the same two-source standard. When at least two sources show a code as expired, it moves to the expired list and stays there so people do not keep trying a dead code. If a game has no redeem system at all, the page says so instead of inventing a list.</p>

<h2 id="leaks">Leaks, rumors and videos</h2>
<p>Unconfirmed leaks and rumors are labeled as such and are never written as if they had already happened. When a written guide is paired with a Fridge video, settings or numbers are taken from the video description or from two other sources, not from memory.</p>

<h2 id="wikis">How we use wikis, trackers and our own videos</h2>
<p>Game wikis and code trackers are where we check numbers, not where we copy words. We read them to confirm a stat, a price or a release date, then write the description, tips and comparisons ourselves. Pictures taken from a wiki are credited on the page under that wiki’s license. Details that only one source mentions are dropped. Where a Fridge video covers a topic, the guide links to it or uses captioned frames from it, so you can see the step happen in the game.</p>

<h2 id="indexing">Which pages we ask search engines to show</h2>
<p>Some pages are mostly a stat table or share most of their wording with sibling pages, such as single pet, weapon, rod or item entries. Those pages stay open for readers who click through from a list, but they carry a noindex tag and are left out of the sitemap until they have enough writing of their own. Our build checks every page for this before it goes live, and a page is put back in the sitemap once it passes.</p>

<h2 id="dates">Visible dates and sources</h2>
<p>Guides show a published date, a “Last updated” date, and, where we relied on outside pages, a Sources list. Bigger changes to the site are logged on the <a href="site-updates.html">site updates</a> page. Thin reference pages that cannot yet meet this standard stay readable but are marked noindex until they have enough original writing.</p>

<h2 id="corrections">How to request a correction</h2>
<p>If a code has stopped working, a step has changed after an update, or a citation no longer matches what the source says, email {email_link()} and include the page link plus what you think is wrong. The claim is rechecked against the original sources before the page is changed. The “Last updated” date moves when the fix goes in. We do not add a new code or stat from one report alone.</p>
<p>Account, Robux or ban problems have to go to official Roblox Support. We cannot override those, and we will not send private tools or downloads.</p>

<h2 id="ads">Independence from ads</h2>
<p>The site may show advertisements, including Google ads, to help pay for the work. Ads are labeled as ads. A link to another site or tool is not a sponsorship unless the page says it is. We do not take payment to list a code as working or to hide a ban risk.</p>

<h2 id="more">Related pages</h2>
<p>See also <a href="about.html">About</a>, <a href="contact.html">Contact</a>, the <a href="disclaimer.html">Disclaimer</a>, <a href="terms.html">Terms of Use</a> and the <a href="privacy-policy.html">Privacy Policy</a>.</p>
<p><a class="btn" href="contact.html">Send a correction</a> <a class="btn ghost" href="about.html">About this site</a></p>
</article></div>"""


UPDATES = [
 ("2026-12-13", "Privacy and ad placement check against Google\u2019s publisher policies", "Every page now starts Google\u2019s tags with cookies off for visitors in the EEA, the UK and Switzerland until a certified consent message is in place, and the Privacy Policy says so. The AdSense script no longer loads on the Privacy Policy, Terms of Use, Disclaimer, Contact or error pages. One Forge description no longer ends with \u201cGet rich.\u201d The macro guides stay up with the same content and the ExoPanda \u201c\u2605 #1 Recommended\u201d badge, but the AdSense script no longer loads on them."),
 ("2026-12-13", "Fridge's own playthrough notes on 19 guides", "Nineteen guides for Scrooms, Steal an Egg, Anime Dice, the Hollow event, Huzz Valley, Speed Monkey Escape, the Fisch macro and The Forge now include Fridge's own experience, written as short articles in his voice. It comes only from what Fridge says and shows in his own videos, each with a link to watch the full playthrough. The Forge hub got Fridge's recommended route and a FAQ, and the ores list got a FAQ too."),
 ("2026-12-13", "Pet and weapon pages merged", "The 40 single Adopt Me pet pages and 55 single RIVALS weapon pages were folded into the Adopt Me pets list and the RIVALS weapons page. Every pet and weapon keeps its own notes section there, and the old addresses redirect to it."),
 ("2026-12-12", "Quality pass across the site", "Pages that were mostly shared template text, such as many single pet, weapon and item entries, are still open to readers but are no longer offered to search engines until they get more original writing ({noindexed} pages in this pass). The older free items guide was merged into the newer one, a broken link on The Forge Prismatic Pickaxe page was fixed, and the long author and footer text repeated on every page was cut down."),
 ("2026-12-12", "Items hub, 41 free and 26 paid items", "The Roblox items section became a searchable hub with Free, Paid and Off sale filters and seven category pages. Twenty-one free items and twenty popular paid items were added, each with a price checked against at least two sources."),
 ("2026-12-12", "Codes refresh and new game wikis", "Every codes page was checked again, for 318 working codes across 40 games. A Road to Area 51 game wiki and a guide to the Fisch Fischmas 3 update, with its new rods, went live."),
 ("2026-12-11", "More item guides", "Ten free item pages and eight popular item pages were added, and the Valkyrie Helm price figures were refreshed."),
 ("2026-12-10", "Items section and a new homepage", "The first six Roblox item guides launched, and the homepage was rebuilt around a live board of working codes."),
 ("2026-12-08", "Codes recheck and four new codes pages", "All codes pages were checked again. New pages cover Anime Pixel Legends, 100 Miles Down the River, Stand Out and Criminal Simulator, plus a page for Roblox promo codes."),
 ("2026-12-07", "Easier to read codes", "Working codes now show in green and expired codes in red on every page, and the homepage was redesigned."),
 ("2026-12-06", "Adopt Me and RIVALS wikis", "Game wikis for Adopt Me and RIVALS went live, each with a hub and ten guides."),
 ("2026-12-05", "Editorial policy and Fisch quests", "The editorial and corrections policy page was published. Fisch gained step-by-step quest guides for its quest rods and crafting recipes for its crafted rods."),
 ("2026-12-04", "Four new game wikis", "Wikis for 99 Nights in the Forest, Half Punch, One Block Horrors But Gun and Snipe For Animals were added, the Fisch wiki grew to cover fish, locations and events, and eight more games got codes pages."),
 ("2026-12-03", "Own-words rewrite and video frames", "Descriptions across the site were rewritten in our own words and checked with a copy detector. Captioned frames from Fridge’s own videos were added to 27 guides."),
 ("2026-12-02", "Thin pages cleaned up", "Short ore entries that were mostly a stat table were set to noindex, leftover placeholder text was removed and the trust pages were expanded."),
 ("2026-11-16", "Fisch game wiki", "A Fisch hub with current codes went up, and Fridge’s AFK Fisch macro video was added to its guide."),
 ("2026-11-15", "The Forge ores for all three worlds", "The Forge ore wiki gained the World 2 and World 3 ores, and Fridge’s voice chat video and race reroll Short were added to their guides."),
 ("2026-11-14", "Games page and The Forge ore wiki", "The Games page became a simple icon grid, and The Forge ore wiki started with its first ores."),
 ("2026-11-12", "Trust pages and a new address", "The site moved to robloxguides.org and gained its privacy policy, terms, contact page and Fridge’s age verification video guide."),
 ("2026-11-11", "The Forge section and codes pages", "The Forge section launched with Fridge’s Forge videos built into its guides, along with codes pages for the most played Roblox games and ten general Roblox guides."),
 ("2026-11-10", "Roblox Guides launches", "The site opened with its first guides, including ten evergreen Roblox help topics such as FPS, lag and account recovery."),
]

def updates_body(noindexed):
    import datetime
    rows = []
    last = None
    for d, title, text in UPDATES:
        human_d = datetime.date.fromisoformat(d).strftime("%B %-d, %Y")
        rows.append(f'<li><p><strong><time datetime="{d}">{human_d}</time> · {title}.</strong> {text.format(noindexed=noindexed)}</p></li>')
    return f"""<div class="wrap">{{CRUMBS}}
<article class="post">
<h1>Site Updates: What Changed on Roblox Guides</h1>
<p class="updated">By <a href="about.html" rel="author">Fridge</a> · <strong>Last updated:</strong> <time datetime="{TRUST_UPDATED_ISO}">{TRUST_UPDATED}</time></p>
<p class="lead">This is the running log of bigger changes to Roblox Guides: new game wikis, codes rechecks, new sections and clean-up work. Small fixes, like a single expired code, show up as a new “Last updated” date on the page itself instead of here.</p>
<h2 id="how">How we keep pages current</h2>
<p>Codes pages are checked against at least two sources and get a fresh date each time. Wikis and item guides are rechecked when a game update lands, when Fridge posts a new video about the topic, or when a reader emails a correction. When a page cannot meet our standard yet, we keep it readable but stop offering it to search engines, and we say so here.</p>
<h2 id="log">Change log</h2>
<ul class="changelog">{''.join(rows)}</ul>
<h2 id="more">Help us keep it right</h2>
<p>Spotted a dead code or a step that changed after an update? Email {email_link()} with the page link. See the <a href="editorial-policy.html">editorial policy</a> for how corrections are checked, or read <a href="about.html">about Fridge</a>.</p>
</article></div>"""
