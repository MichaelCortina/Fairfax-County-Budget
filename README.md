# Fairfax Budget Trends

An independent website that breaks down Fairfax County, Virginia's adopted budgets from FY 2018 to FY 2027 into year-over-year trends. It is not an official Fairfax County website.

The site has two pages:

- **General Fund** (`docs/index.html`): spending by program area and revenue by source, a breakdown for each year, ten-year trends by department, a two-year comparison tool, and links to each year's budget volumes and department chapters.
- **Capital budget** (`docs/capital.html`): the capital construction program by project type and by funding source, with optional debt service, plus the same year, category and comparison views.

Both pages are self-contained HTML files with no build-time dependencies in the browser. They follow the viewer's light or dark system setting.

## Project layout

```
data/
  general_fund.py   General Fund receipts and disbursements, FY 2018-FY 2027, plus detail lines
  capital.py        Capital construction program by project type and funding source, FY 2018-FY 2027
  csv/              The same figures as long-format CSV files (generated)
src/
  general_fund.template.html   Template for the General Fund page
  capital.template.html        Template for the capital page (shares the General Fund page's styles)
scripts/
  build_general_fund.py   Builds docs/index.html, including document and chapter links
  build_site.py           Builds both pages into docs/ (runs build_general_fund.py first)
  export_csv.py           Writes data/csv/general_fund.csv and data/csv/capital.csv
docs/
  index.html, capital.html   The built website, served by GitHub Pages
  .nojekyll                  Tells GitHub Pages to serve the files as they are
```

## Building

Requires Python 3.8 or later and nothing else.

```
python3 scripts/build_site.py
python3 scripts/export_csv.py
```

The built pages in `docs/` can be hosted as static files anywhere. They load one font from Google Fonts.

To check that the data adds up, run `python3 data/general_fund.py` and `python3 data/capital.py`. Each prints the difference between the category sums and the county's published totals for every year, which should all be 0.

## Publishing with GitHub Pages

The site is published from the `docs/` folder of the `main` branch:

1. On GitHub, open the repository's **Settings > Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**, then choose the **main** branch and the **/docs** folder, and select **Save**.
3. After a minute or two the site is live at https://michaelcortina.github.io/Fairfax-County-Budget/.

To update the site, change the data or templates, run `python3 scripts/build_site.py`, and commit and push the rebuilt files in `docs/`. GitHub Pages republishes on every push to `main`.

## Sources

All figures are adopted budgets from Fairfax County's Adopted Budget Plans, not year-end actuals.

- General Fund figures come from the "Where It Comes From" (receipts) and "Where It Goes" (disbursements) charts in Volume 1 of each year's Adopted Budget Plan.
- Capital figures come from the Capital Projects Overview chapter in the Overview volume of each year's Adopted Budget Plan.
- Links to every source PDF are listed on each page under "Budget documents" and in `scripts/build_general_fund.py`.

## Notes on the data

- The county regrouped its General Fund program areas in FY 2021. The site combines them into nine groups that are comparable across all ten years. The by-year view shows the county's own labels.
- FY 2021 revenue was held flat at the FY 2020 adopted level as a COVID-19 precaution.
- FY 2027 Parks & libraries spending includes park capital projects, so it is marked with an asterisk and left out of "grew fastest" comparisons.
- For FY 2024 the county's capital chart prints $19,177,615 for commitments and maintenance while its text and totals use $19,477,615. The data uses the figure that adds up.
- The NOVA Parks contribution is counted under Other projects in the capital data, since it is a separate bond-funded line only through FY 2024.

## Adding a new fiscal year

1. Add the year's figures to `data/general_fund.py` and `data/capital.py`, and run both files to check the sums.
2. Add the year's document and chapter links in `scripts/build_general_fund.py` and the Capital Projects Overview link in `data/capital.py`.
3. Extend the year ranges (`range(2018, 2028)`) in the scripts.
4. Rebuild with `python3 scripts/build_site.py`, then commit and push `docs/`.
