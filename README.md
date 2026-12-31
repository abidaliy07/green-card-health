# Green Card Health

Website for green card medical exams (Form I-693) at two Bronx offices.

- `build.py` holds the phone numbers, price, hours, domain and page layout
- `src/posts.py` holds the blog articles
- `src/site.css` holds the styles
- `static/` holds the photos, fonts and icons

Run `python3 build.py` to build the site into `dist/`. No other software is needed.

Every change to `main` is built and published by GitHub Pages. Until the domain is connected, the site is published at a review address and hidden from search engines. When the domain is ready, set `SITE` in `build.py` and delete the `BASE` line in `.github/workflows/deploy.yml`.
