"""Publish (or schedule) the articles in an article module.

Usage: python3 publish.py <module_name> <featured_image_dir>
The module defines ARTICLES (see example_articles.py). date_gmt=None publishes now;
a date_gmt like '2026-12-05T13:00:00' schedules it (then CONFIRM it went live).
"""
import importlib, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from blocks import *
from wp import req

mod = importlib.import_module(sys.argv[1]); imgdir = sys.argv[2]
AUTHOR = open(os.path.join(os.path.dirname(__file__), 'author.html')).read()
existing = {t['slug']: t['id'] for t in req('GET', '/wp/v2/tags&per_page=100')}
for x in mod.ARTICLES:
    slug = x['slug']
    if req('GET', f'/wp/v2/posts&slug={slug}&status=any&context=edit&_fields=id'):
        print('exists', slug); continue
    tag_ids = []
    for name, ts in x['tags']:
        if ts not in existing:
            existing[ts] = req('POST', '/wp/v2/tags', {'name': name, 'slug': ts})['id']
        tag_ids.append(existing[ts])
    f = os.path.join(imgdir, f'{slug}-featured-hd.webp')
    m = req('POST', '/wp/v2/media', None, ['-H', 'Content-Type: image/webp', '-H', f'Content-Disposition: attachment; filename={os.path.basename(f)}', '--data-binary', '@' + f])
    c = x['card']; ct = c['title'].replace('<br>', ' ')
    req('POST', f"/wp/v2/media/{m['id']}", {'alt_text': f"Title card reading {ct}: {c['sub']}", 'title': ct})
    cid, cname, cslug = x['cat']
    tail = ([BRANDS(x['tags']), ''] if x['tags'] else []) + [AUTHOR, '', *SOURCES(x['sources']), '',
            BREAD(cname.replace('&amp;', '&'), cslug, x['title'].replace('&rsquo;', "'"), slug)]
    body = {'title': x['title'], 'slug': slug, 'content': '\n'.join(x['body']() + tail), 'excerpt': x['excerpt'],
            'categories': [cid], 'tags': tag_ids, 'featured_media': m['id'], 'comment_status': 'closed',
            'ping_status': 'closed', 'author': 1, 'meta': {'jetpack_publicize_feature_enabled': False}}
    if x.get('date_gmt'):
        body.update(status='future', date_gmt=x['date_gmt'])
    else:
        body['status'] = 'publish'
    p = req('POST', '/wp/v2/posts', body)
    print(slug, p.get('id'), p.get('status'), p.get('link'), p.get('message', ''))
    req('POST', '/rankmath/v1/updateMeta', {'objectType': 'post', 'objectID': p['id'],
        'meta': {'rank_math_title': x['seo_title'], 'rank_math_description': x['desc'], 'rank_math_focus_keyword': x['focus']}})
