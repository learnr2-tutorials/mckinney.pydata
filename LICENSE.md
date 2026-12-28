# MIT License

Copyright (c) 2026 mckinney.pydata authors

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
“Software”), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be included
in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Material from *Python for Data Analysis*

The tutorials accompany [*Python for Data Analysis*, 3rd
edition](https://wesmckinney.com/book/) by Wes McKinney, whose text is
copyright Wes McKinney, all rights reserved. The tutorials restate the
book’s points in their own words and copy none of its text or figures.
The datasets in `inst/tutorials/*/data/` come from the book’s
repository, [wesm/pydata-book](https://github.com/wesm/pydata-book)
(`3rd-edition` branch), whose code and materials are under the MIT
license. Each tutorial ships its own copy of the files it uses, and its
`data/README.txt` gives each file’s source and any conversion. Where the
data themselves come from another body, the original source is named
here too:

| Tutorial | Data files | Source and license |
|----|----|----|
| `preliminaries` | `tips.csv`, `macrodata.csv` | Book repository (MIT), `examples/`. Tips: Bryant and Smith (1995), *Practical Data Analysis* (Irwin). Macrodata: Federal Reserve Bank of St. Louis and Bureau of Labor Statistics (public domain). |
| `builtin-data-structures` | `segismundo.txt` | Book repository (MIT), `examples/`. Verse by Calderón de la Barca (public domain). |
| `pandas-basics` | `yahoo_price.csv`, `yahoo_volume.csv` | Converted from the book repository’s `examples/*.pkl` (MIT). Prices and volumes originally from Yahoo! Finance. |
| `data-loading` | `ex4.csv`, `ex5.csv`, `ex6.csv`, `ex1.xlsx` | Book repository (MIT), `examples/`. |
| `data-loading`, `data-cleaning` | `fdic_failed_bank_list.html` | Book repository (MIT), `examples/`. US Federal Deposit Insurance Corporation failed-bank list (US government, public domain). |
| `data-loading` | `Performance_MNR.xml` | Book repository (MIT), `datasets/mta_perf/`. New York Metropolitan Transportation Authority. |
| `data-loading` | `pandas_issues.json` | One saved reply from GitHub’s REST API for the pandas repository (BSD 3-clause project), requested 28 December 2026. |
| `data-wrangling`, `plotting-and-visualization`, `time-series` | `macrodata.csv` | As in `preliminaries`. |
| `plotting-and-visualization` | `spx.csv`, `tips.csv` | Book repository (MIT). S&P 500 closes from Yahoo! Finance according to the book. |
| `data-aggregation`, `time-series` | `stock_px.csv` (and `tips.csv` in `data-aggregation`) | Book repository (MIT), `examples/`. Prices from Yahoo! Finance according to the book. |
| `modeling-libraries` | `train.csv`, `test.csv` | Book repository (MIT), `datasets/titanic/`. Kaggle’s “Titanic - Machine Learning from Disaster” competition data; no separate license is stated in the repository. |
| `bitly-data` | `example.txt` | Book repository (MIT), `datasets/bitly_usagov/`. Bitly and USA.gov click feed, 16 March 2012; no separate license is stated in the repository. |
| `baby-names` | `babynames.tar.xz` | Book repository (MIT), `datasets/babynames/`. US Social Security Administration national baby-name files (US government data). |
| `usda-food` | `database.json.gz` | Book repository (MIT), `datasets/usda_food/`. US Department of Agriculture food nutrient database (US government data), converted to JSON by Ashley Williams. |
| `movielens` | none | No MovieLens data ship. GroupLens Research (University of Minnesota) does not allow redistribution without its permission, so students download `ml-1m.zip` from <https://files.grouplens.org/datasets/movielens/ml-1m.zip>. |
| `fec-donations` | `fec.csv.xz` | Book repository (MIT), `datasets/fec/`. US Federal Election Commission 2012 presidential contribution records (US government data). Five of 16 columns, every row. |

See
[`inst/COPYRIGHTS`](https://learnr2-tutorials.github.io/mckinney.pydata/inst/COPYRIGHTS)
for details.
