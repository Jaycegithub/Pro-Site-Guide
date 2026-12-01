"""WordPress REST helper for prositeguide.com.

Authentication: NONE is stored here. The environment's network secret for
prositeguide.com (Basic auth, WordPress application password) is injected by the
session's network proxy. Never add credentials to this file.
"""
import json, subprocess

B = 'https://prositeguide.com/index.php?rest_route='


def req(method, route, body=None, extra=()):
    cmd = ['curl', '-sS', '-m', '120', '-X', method, B + route, *extra]
    if body is not None:
        with open('/tmp/_wp_body.json', 'w') as f:
            json.dump(body, f)
        cmd += ['-H', 'Content-Type: application/json', '--data-binary', '@/tmp/_wp_body.json']
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    return json.loads(out)


def all_posts():
    """Every post (published, scheduled, draft) with title and H2/H3 headings, for the duplicate check."""
    import re, html
    posts = []
    for page in range(1, 10):
        d = req('GET', f'/wp/v2/posts&per_page=100&page={page}&status=publish,future,draft&context=edit&_fields=id,slug,status,title,content')
        if not isinstance(d, list) or not d:
            break
        posts += d
    return [{'slug': p['slug'], 'status': p['status'], 'title': html.unescape(p['title']['raw']),
             'headings': [html.unescape(re.sub('<[^>]+>', '', h)) for h in re.findall(r'<h[23][^>]*>(.*?)</h[23]>', p['content']['raw'])]}
            for p in posts]
