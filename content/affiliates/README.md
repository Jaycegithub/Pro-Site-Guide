# Affiliate programs

**Master list:** `all-affiliate-links.tsv` has every saved link (213) in one table: program, network, asset name, tracking link, landing page, blocks.py key, coupon and expiry. Latest article audit: `article-fit-audit-2026-12-28.md`.

Use affiliate links only where they genuinely help the reader. Always use `rel="sponsored nofollow noopener"` and `target="_blank"`, and a disclosure at the top of the article. Never copy prices from link names or banners; check the brand's official site first.

| Brand | Network | Link or key | Per-article tracking | Notes |
|---|---|---|---|---|
| WordPress.com, Jetpack, Pressable, WooCommerce, Akismet, Sensei, WP Job Manager | impact.com (Automattic) | `a('wpcom' / 'jetpack' / ...)` in `content/tools/blocks.py` | `?subId1=<slug>` (added automatically) | |
| Namecheap | impact.com | `nc()` in `content/tools/example_articles.py` (deep link to any page with `&u=`), plus `nc_*` keys in blocks.py; all 54 assets and coupons in `namecheap-assets.tsv` | `subId1=<slug>` | Coupon rule: only program coupons, shown with the full offer, code and expiry, no click-to-reveal. Most coupons have no code and say "Ongoing", and Namecheap blocks our price checks, so don't publish coupon prices unless confirmed on namecheap.com. No link shorteners or redirects. |
| More Automattic assets (WordPress.com pricing, builder, domains, ecommerce, themes, courses, Studio, WooCommerce, WooPayments, Pressable pricing, Spacefast, every Jetpack product) | impact.com (Automattic) | `wpcom_*`, `woocommerce`, `woopayments`, `pressable_*`, `spacefast`, `jp_*` in blocks.py; full list in `automattic-assets.tsv` | `?subId1=<slug>` | Programme rules (commission, banned practices) in `impact-programs.md`. No UTM tags on Automattic links. |
| InMotion Hosting | impact.com | `a('inmotion', ...)` (general short link) or `im_*` product keys (pricing, shared, wp, woo, vps, managed_vps, domains, reseller); all 24 links in `inmotion-hover-assets.tsv` | `subId1=` on `im_*` keys | Shared, WordPress, VPS and dedicated hosting. 90-day cookie |
| Hover | impact.com | `a('hover', ...)` (general short link) or `hover_*` keys (email, com, org, ca); all 16 links in `inmotion-hover-assets.tsv` | `subId1=` on `hover_*` keys | Domain registrar. Free WHOIS privacy on supported domains |
| GoDaddy | CJ | `a('gd_domain' / 'gd_hosting' / ...)`, full list in `godaddy-cj-links.md` | `?sid=<slug>` (added automatically) | |
| Cloudways | Cloudways' own affiliate program | `a('cloudways', ...)`, link https://www.cloudways.com/en/?id=2229219 | none (the link already has `?id=`) | Managed cloud hosting. Fits hosting comparisons, WordPress speed, moving to a new host, agencies and growing sites. Cloudflare blocks automated checks of cloudways.com from our cloud tools, so test the link in a normal browser. |
| MemberPress | MemberPress' own affiliate program | `a('memberpress', ...)`, link https://memberpress.com/?aff=prositeguide | none | Paid WordPress membership plugin (memberships, content restriction, courses). Fits membership, paid content, courses and password-protection articles. memberpress.com blocks automated checks, so test the link in a normal browser. |

## InMotion and Hover notes (Dec 28, 2026)

- Neither program has coupons; all text links are "ongoing".
- Don't use InMotion's old Managed VPS link (352893): its landing page URL has a typo. Use `im_managed_vps` (4219948).
- InMotion's "Shared Hosting - LP Variant" (2771450) carries a UTM tag; prefer `im_shared`.
- The prices in Hover's link names are out of date. On Dec 28, hover.com showed .com at $19.99/year (the link says $17.99) and email from $36/year per mailbox (Titan Pro, 10 GB; the link says $20/year). Never copy prices from asset names; check hover.com first.
- inmotionhosting.com blocks automated checks (403), but the tracking redirects work.
