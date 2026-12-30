# Chula Vista Smoke & Market website

Hosted on GitHub Pages from the root of `main`. Sister site: `little-italy-site`.

**Edit:** change text, brands or store details in `tools/build.py` (design in `tools/style.css`), then run

    python3 tools/build.py && cp -r tools/dist/. .

and commit. Don't edit the HTML by hand; the next build overwrites it.

Live at https://chulavistasmoke.com (domain at Hostinger, DNS points to GitHub Pages; keep the `CNAME` file).
