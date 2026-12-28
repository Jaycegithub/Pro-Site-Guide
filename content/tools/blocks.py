"""Gutenberg block helpers matching the existing ProSiteGuide post format."""
import json, html

AFF = {
    "wpcom": "https://automattic.pxf.io/c/8231073/1919834/22744",
    "jetpack": "https://automattic.pxf.io/c/8231073/1946458/22744",
    "pressable": "https://automattic.pxf.io/c/8231073/2021364/22744",
    "woo": "https://automattic.pxf.io/c/8231073/1946431/22744",
    "akismet": "https://automattic.pxf.io/c/8231073/2021511/22744",
    "sensei": "https://automattic.pxf.io/c/8231073/2021367/22744",
    "wpjm": "https://automattic.pxf.io/c/8231073/2021366/22744",
    # More Automattic assets (full list: content/affiliates/automattic-assets.tsv)
    "wpcom_pricing": "https://automattic.pxf.io/c/8231073/1919835/22744",
    "wpcom_builder": "https://automattic.pxf.io/c/8231073/1927397/22744",
    "wpcom_ai_builder": "https://automattic.pxf.io/c/8231073/3818201/22744",
    "wpcom_domains": "https://automattic.pxf.io/c/8231073/1946432/22744",
    "wpcom_ecommerce": "https://automattic.pxf.io/c/8231073/1919844/22744",
    "wpcom_business": "https://automattic.pxf.io/c/8231073/4050133/22744",
    "wpcom_blog": "https://automattic.pxf.io/c/8231073/2101725/22744",
    "wpcom_themes": "https://automattic.pxf.io/c/8231073/3134192/22744",
    "wpcom_course": "https://automattic.pxf.io/c/8231073/1946433/22744",
    "wpcom_design": "https://automattic.pxf.io/c/8231073/2021365/22744",
    "wpcom_studio": "https://automattic.pxf.io/c/8231073/3134357/22744",
    "wpcom_vs_wix": "https://automattic.pxf.io/c/8231073/2101727/22744",
    "wpcom_vs_godaddy": "https://automattic.pxf.io/c/8231073/2101731/22744",
    "woocommerce": "https://automattic.pxf.io/c/8231073/1946428/22744",
    "woopayments": "https://automattic.pxf.io/c/8231073/1969108/22744",
    "pressable_pricing": "https://automattic.pxf.io/c/8231073/3134347/22744",
    "pressable_woo": "https://automattic.pxf.io/c/8231073/3436741/22744",
    "spacefast": "https://automattic.pxf.io/c/8231073/4151926/22744",
    "jp_backup": "https://automattic.pxf.io/c/8231073/1946456/22744",
    "jp_boost": "https://automattic.pxf.io/c/8231073/1946457/22744",
    "jp_security": "https://automattic.pxf.io/c/8231073/1946472/22744",
    "jp_scan": "https://automattic.pxf.io/c/8231073/1946464/22744",
    "jp_antispam": "https://automattic.pxf.io/c/8231073/1946455/22744",
    "jp_stats": "https://automattic.pxf.io/c/8231073/1946474/22744",
    "jp_social": "https://automattic.pxf.io/c/8231073/1946473/22744",
    "jp_creator": "https://automattic.pxf.io/c/8231073/1946463/22744",
    "jp_videopress": "https://automattic.pxf.io/c/8231073/1946475/22744",
    "jp_ai": "https://automattic.pxf.io/c/8231073/1946454/22744",
    # Namecheap product links (full list: content/affiliates/namecheap-assets.tsv; deep links: nc() in example_articles.py)
    "nc_domains": "https://namecheap.pxf.io/c/8231073/2176068/5618",
    "nc_hosting": "https://namecheap.pxf.io/c/8231073/2176070/5618",
    "nc_bundle": "https://namecheap.pxf.io/c/8231073/738164/5618",
    "nc_ssl": "https://namecheap.pxf.io/c/8231073/408767/5618",
    "nc_beast": "https://namecheap.pxf.io/c/8231073/675272/5618",
    "nc_starter_kit": "https://namecheap.pxf.io/c/8231073/4215547/5618",
    "nc_vpn": "https://namecheap.pxf.io/c/8231073/4206964/5618",
    "nc_vps": "https://namecheap.pxf.io/c/8231073/624643/5618",
    "nc_promos": "https://namecheap.pxf.io/c/8231073/471235/5618",
    # Other impact.com programs (see content/affiliates/impact-programs.md)
    "inmotion": "https://partners.inmotionhosting.com/m4A93a",
    "hover": "https://hover-affiliates.pxf.io/k4dBOd",
    # InMotion and Hover product links (full list: content/affiliates/inmotion-hover-assets.tsv)
    "im_pricing": "https://partners.inmotionhosting.com/c/8231073/3781903/4222?p_prod=pricing&p_type=pricing",
    "im_shared": "https://partners.inmotionhosting.com/c/8231073/353729/4222?p_prod=bh&p_type=bh",
    "im_wp": "https://partners.inmotionhosting.com/c/8231073/353730/4222?p_prod=wp&p_type=wp-promo",
    "im_woo": "https://partners.inmotionhosting.com/c/8231073/900210/4222?p_type=woocommerce-hosting&p_prod=wp",
    "im_vps": "https://partners.inmotionhosting.com/c/8231073/832689/4222?p_prod=vps&p_type=vps-hosting",
    "im_managed_vps": "https://partners.inmotionhosting.com/c/8231073/4219948/4222?p_prod=mvps&p_type=managed-vps",
    "im_domains": "https://partners.inmotionhosting.com/c/8231073/875877/4222?p_type=domains&p_prod=domains",
    "im_reseller": "https://partners.inmotionhosting.com/c/8231073/353727/4222?p_type=reseller-hosting&p_prod=rh",
    "hover_email": "https://hover-affiliates.pxf.io/c/8231073/1965765/9658",
    "hover_com": "https://hover-affiliates.pxf.io/c/8231073/1965763/9658",
    "hover_org": "https://hover-affiliates.pxf.io/c/8231073/1965764/9658",
    "hover_ca": "https://hover-affiliates.pxf.io/c/8231073/1965761/9658",
    # GoDaddy via CJ (see content/affiliates/godaddy-cj-links.md)
    "gd_domain": "https://www.tkqlhce.com/click-101932573-11067151",
    "gd_home": "https://www.dpbolvw.net/click-101932573-10378406",
    "gd_hosting": "https://www.dpbolvw.net/click-101932573-10378494",
    "gd_wp_hosting": "https://www.kqzyfj.com/click-101932573-14505098",
    "gd_builder": "https://www.anrdoezrs.net/click-101932573-17374779",
    "gd_m365": "https://www.jdoqocy.com/click-101932573-11725882",
    "gd_email": "https://www.jdoqocy.com/click-101932573-17173101",
    "gd_ssl": "https://www.dpbolvw.net/click-101932573-11658701",
    "gd_security": "https://www.dpbolvw.net/click-101932573-12995378",
    "gd_backup": "https://www.jdoqocy.com/click-101932573-17258384",
    "gd_auctions": "https://www.jdoqocy.com/click-101932573-10419685",
    "gd_ddc": "https://www.anrdoezrs.net/click-101932573-15624319",
    # Cloudways (own affiliate program; link already carries ?id=)
    "cloudways": "https://www.cloudways.com/en/?id=2229219",
    # MemberPress (own affiliate program)
    "memberpress": "https://memberpress.com/?aff=prositeguide",
}
SITE = "https://prositeguide.com"


def a(key, text, sub):
    if key in ("cloudways", "memberpress", "inmotion", "hover"):  # no per-article sub-ID
        url = AFF[key]
    else:
        param = "sid" if key.startswith("gd_") else "subId1"  # CJ uses sid, impact.com uses subId1
        sep = "&" if "?" in AFF[key] else "?"  # some links already carry parameters
        url = f"{AFF[key]}{sep}{param}={sub}"
    return f'<a href="{url}" target="_blank" rel="sponsored nofollow noopener">{text}</a>'


def il(slug, text):
    return f'<a href="{SITE}/{slug}/">{text}</a>'


def P(t, cls=None):
    if cls:
        return f'<!-- wp:paragraph {{"className":"{cls}"}} --><p class="{cls}">{t}</p><!-- /wp:paragraph -->'
    return f'<!-- wp:paragraph --><p>{t}</p><!-- /wp:paragraph -->'


def H2(t): return f'<!-- wp:heading --><h2 class="wp-block-heading">{t}</h2><!-- /wp:heading -->'
def H3(t): return f'<!-- wp:heading {{"level":3}} --><h3 class="wp-block-heading">{t}</h3><!-- /wp:heading -->'


def UL(items):
    return '<!-- wp:list --><ul class="wp-block-list">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul><!-- /wp:list -->'


def OL(items):
    return '<!-- wp:list {"ordered":true} --><ol class="wp-block-list">' + ''.join(f'<li>{i}</li>' for i in items) + '</ol><!-- /wp:list -->'


def TABLE(head, rows):
    h = ''.join(f'<th>{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<!-- wp:table --><figure class="wp-block-table"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></figure><!-- /wp:table -->'


DISCLOSURE = ('<!-- wp:paragraph {"className":"psg-aff-note"} -->\n<p class="psg-aff-note"><em>This guide contains affiliate links. '
              'If you buy through them, we may earn a commission at no extra cost to you. It never changes our recommendations. '
              '<a href="https://prositeguide.com/affiliate-disclosure/">Learn more</a>.</em></p>\n<!-- /wp:paragraph -->')


def QUICK(lead, link_html):
    return ('<!-- wp:html --><aside class="psg-aff-top" aria-label="Quick pick"><span class="psg-aff-top-k">Quick pick</span>'
            f'<p><strong>{lead}</strong> {link_html}</p><p class="psg-aff-top-d">We may earn a commission at no extra cost to you. '
            'It never changes our recommendations.</p></aside><!-- /wp:html -->')


def FAQ(pairs):
    out = [H2('FAQ')]
    for q, ans in pairs:
        out += [H3(q), P(ans)]
    return out


def BRANDS(tags):
    links = ''.join(f'<a href="{SITE}/tag/{slug}/">{name}</a>' for name, slug in tags)
    return f'<!-- wp:html --><nav class="psg-brands" aria-label="Brands in this guide"><span>Brands in this guide:</span>{links}</nav><!-- /wp:html -->'


def SOURCES(items):
    return [H2('Sources'), UL([f'<a href="{u}">{t}</a>' for t, u in items])]


def BREAD(cat_name, cat_slug, title, slug):
    d = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": cat_name, "item": f"{SITE}/category/{cat_slug}/"},
        {"@type": "ListItem", "position": 3, "name": title, "item": f"{SITE}/{slug}/"}]}
    return f'<!-- wp:html --><script type="application/ld+json" class="psg-breadcrumb">{json.dumps(d)}</script><!-- /wp:html -->'


CONSULT = P('Want this handled for you? ProSiteGuide builds and maintains fast, secure WordPress sites. '
            '<a href="mailto:prositeguidejayce@gmail.com?subject=Website%20consultation">Book a free consultation</a>.')


def IMG(mid, url, alt, cap, w, h):
    return (f'<!-- wp:image {{"id":{mid},"sizeSlug":"full","linkDestination":"none"}} -->\n'
            f'<figure class="wp-block-image size-full"><img src="{url}" alt="{html.escape(alt)}" class="wp-image-{mid}" width="{w}" height="{h}" loading="lazy"/>'
            f'<figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:image -->')
