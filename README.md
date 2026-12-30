# Chula Vista Smoke & Market website

Hosted on GitHub Pages from the root of `main`. Sister site: `little-italy-site`.

**Edit:** change text, brands or store details in `tools/build.py` (design in `tools/style.css`), then run

    python3 tools/build.py && cp -r tools/dist/. .

and commit. Don't edit the HTML by hand; the next build overwrites it.

**Launch on chulavistasmoke.com:** set `LIVE = True` in `tools/build.py`, rebuild, and add a `CNAME` file containing `chulavistasmoke.com`. Until then every page tells Google not to list it.
