"""Featured image template (navy brand style, 1200x630 rendered at 2x = 2400x1260).

Usage: from card import page; html = page(eyebrow, title_with_<br>, subtitle, illustration_html)
Write it to card-<slug>.html, list the slugs in slugs.json, run `node shot.js`, then convert
card-<slug>.png to <slug>-featured-hd.webp (Pillow, quality 88). Look at the image before publishing.
Illustration: white rounded cards (class="card") showing the article's topic, about 570x480px.
"""
import os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
CSS = f'''@font-face{{font-family:I;src:url(file://{F}/Inter-Bold.ttf);font-weight:700}}
@font-face{{font-family:I;src:url(file://{F}/Inter-Medium.ttf);font-weight:500}}
@font-face{{font-family:I;src:url(file://{F}/Inter-SemiBold.ttf);font-weight:600}}
*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;font-family:I;color:#fff;position:relative;overflow:hidden}}
.l{{position:absolute;left:72px;top:0;bottom:0;width:470px;display:flex;flex-direction:column;justify-content:center}}
.e{{color:#93C5FD;font-weight:600;font-size:19px;letter-spacing:1.5px;text-transform:uppercase}}
h1{{font-size:64px;line-height:1.04;margin:18px 0 0;font-weight:700;letter-spacing:-1.5px}}
.s{{color:#CBD5E1;font-size:25px;line-height:1.38;font-weight:500;margin-top:24px}}
.b{{position:absolute;left:72px;bottom:44px;font-size:20px;font-weight:700;opacity:.95}}
.ill{{position:absolute;right:56px;top:50%;transform:translateY(-50%)}}
.card{{background:#fff;color:#0F172A;border-radius:18px;box-shadow:0 30px 60px rgba(0,0,0,.35)}}'''
BG = 'radial-gradient(circle at 78% 45%,#1E3A8A 0%,#0F172A 55%,#0B1120 100%)'


def page(e, t, s, ill):
    return (f'<html><head><style>{CSS}</style></head><body style="background:{BG}"><div class="l"><div class="e">{e}</div>'
            f'<h1>{t}</h1><div class="s">{s}</div></div><div class="ill">{ill}</div>'
            f'<div class="b">ProSite<span style="color:#60A5FA">Guide</span></div></body></html>')
