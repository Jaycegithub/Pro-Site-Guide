# Daily article runbook (ProSiteGuide)

Follow `/CLAUDE.md` (standing rules) as well as this file.

## 0. Before you start
- WordPress access comes from the environment's network secret for `prositeguide.com`
  (Basic auth with a WordPress application password). It is injected by the network proxy.
  Test: `python3 -c "import sys; sys.path.insert(0,'content/tools'); from wp import req; print(req('GET','/wp/v2/users/me&context=edit').get('slug'))"`
  If this does not print a username, STOP and tell the owner the WordPress credential is missing
  (they add it under the environment's settings > Network secrets). Never ask for a password in chat
  and never write one into a file.
- Google Sheet: `175OG7f6SlBm-aY2Yho4GUsIg-5na-vVNt-99Do4CAR0`. Today's row in the "Daily Blog Plan" tab:
  Nov 30 is row 9, December day D is row 9 + D. Columns: D primary keyword, E secondary keywords,
  I angle, J title, K slug, M internal links, N affiliate/money angle, O Done, P Live URL, Q duplicate check.
- If the Google Sheets tools are not available (scheduled runs have no connectors), use
  `content/tools/december_plan.json` (same plan: title, slug, keywords, angle, links and the tips the article
  must cover) and say in the report that the sheet still needs updating. Before writing, check WordPress for a
  post with that slug; if it already exists, the article is done.
- The "Post Captions" tab (row 5 + D for December day D) holds the social captions for the article.
  The article MUST cover the tips listed in that day's Facebook caption, so the captions stay accurate.

## 1. Duplicate check (required every time)
- `from wp import all_posts` and compare today's title, primary and secondary keywords against EVERY
  post's title and H2/H3 headings (published, scheduled, draft).
- If an existing article already covers the topic or has a section on it, do NOT write it. Pick a new topic
  with real search volume (see step 2), update the Daily Blog Plan row (C to N, Q, R, S), the Social Media Plan
  hook and the Post Captions row, then continue.
- Write the result in column Q.

## 2. Keywords Everywhere (only if a new topic is needed)
- Check the "Keyword Bank" tab first; never pay for a keyword twice.
- `content/tools/ke.py` (`ke([...])`) uses the environment's saved API key. Keep each run small
  (under ~50 keywords), add results to the Keyword Bank, and update "Credits left today" in "KE Credit Budget".

## 3. Research and write
- Verify every fact on official sources (vendor docs, help centres, laws). Leave out anything you can't confirm.
- At least 2,000 words of body text. General audience (small businesses, professionals, creators).
- Copy the structure of `example_articles.py`: DISCLOSURE (only if there are affiliate links), Quick answer,
  Key takeaways, QUICK box, question-style H2s, tables, FAQ, Conclusion, a psg-related-money line, sources.
- Affiliate links only where they genuinely fit (`a('jetpack', text, sub)` etc. in blocks.py; Namecheap
  helper `nc()` is in example_articles.py; all affiliate keys, including GoDaddy `gd_*`, `cloudways` and `memberpress`, are listed in `content/affiliates/README.md`). Internal links only to slugs that exist.
- Save the module as `content/daily-articles-<yyyy-mm>/<mmdd>_article.py`.

## 4. Featured image
- `content/tools/card.py` + `shot.js` (Playwright is pre-installed). Navy style, topic illustration on the right.
  Output `<slug>-featured-hd.webp` (2400x1260). Look at the image before publishing.

## 5. Publish and confirm
- `cd content/tools && python3 publish.py <module> <image_dir>` (module importable via PYTHONPATH).
- Fetch the live URL and confirm HTTP 200, the title, and that the content is there.
- Daily Blog Plan: O = TRUE, P = live URL, Q = duplicate-check note.

## 6. Commit
- Commit the article module and image to the working branch and push. Never commit credentials.

## 7. Report
- Short summary: title, word count, live link, anything left out or not confirmed, credits used.
