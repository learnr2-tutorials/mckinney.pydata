# Plan: mckinney.pydata

One row per tutorial, in `ordering`. Read
[`PROJECT-GUIDE.md`](https://learnr2-tutorials.github.io/mckinney.pydata/PROJECT-GUIDE.md)
first, and copy the reference tutorial, `inst/tutorials/preliminaries/`.
Book pages are `https://wesmckinney.com/book/<page>.html`. Data paths
under “Source” are in the book’s repository,
[wesm/pydata-book](https://github.com/wesm/pydata-book), `3rd-edition`
branch.

**Status:** all 19 are written. 14 (`movielens`) ships no data:
GroupLens does not allow redistribution, so students download
`ml-1m.zip` from GroupLens and the render downloads it too.

## How chapters map to tutorials

- **Chapters 1 to 12 are one tutorial each**, so for them `ordering`
  equals the chapter number.
- **Chapter 1 (Preliminaries) gets a real tutorial.** It has no code
  notebook, no dataset, and no worked example, but it introduces
  structured data, the library ecosystem, the book’s display settings,
  and the book’s data. The tutorial computes with two of the book’s own
  datasets, `tips.csv` and `macrodata.csv`, which later chapters use
  again (departure recorded in the project guide).
- **Chapter 5 (Getting Started with pandas) is not split.** It is long,
  but its only dataset is the Yahoo stock prices of section 5.3, and its
  other examples are made-up frames of a few rows. Split in two, each
  half would be a tour of toy frames. One tutorial puts sections 5.1 and
  5.2 on the chapter’s state-population frames and section 5.3 on the
  stock data.
- **Chapter 13 (Data Analysis Examples) is split into five tutorials**,
  one per section, because each section is a separate analysis of a
  separate dataset. They take orderings 13 to 17, so from 13 on
  `ordering` no longer equals the chapter number. Each title is the
  section’s title.
- **Both appendices get a tutorial** (orderings 18 and 19). Appendix A
  is substantial NumPy material. Appendix B covers IPython magics, which
  run in a student’s Jupyter-rendered `work.qmd` but not in our
  reticulate-rendered answers (see the notes for 19). Drop 19 if the
  person decides IPython workflow is out of scope.

## Tutorials

| \# | Slug | Title | Chapter | Topic 1 and its data | Topic 2 and its data | Status |
|----|----|----|----|----|----|----|
| 1 | `preliminaries` | Preliminaries | [Ch 1](https://wesmckinney.com/book/preliminaries.html) | **Structured data and the essential libraries** (1.1–1.3): column types, counts, tip percentages, and a fitted line with **pandas**, **NumPy**, **Matplotlib**. `tips.csv` (`examples/tips.csv`). | **Setup, display settings, and the book’s data** (1.4–1.6): library versions, the 1959 Q1 placeholder in `infl`, NumPy print options, unemployment and inflation over time. `macrodata.csv` (`examples/macrodata.csv`). | Written |
| 2 | `python-basics` | Python Language Basics, IPython, and Jupyter Notebooks | [Ch 2](https://wesmckinney.com/book/python-basics.html) | **Language semantics, numbers, and strings** (2.1–2.3, through Bytes and Unicode): a script run with `python`, introspection, references, mutability, strong typing, integer and float arithmetic, f-strings, bytes per encoding. The chapter’s own example values; no dataset. | **Booleans, dates, and control flow** (rest of 2.3): casting, `None`, `datetime` and `timedelta`, `for`/`continue`/[`break`](https://rdrr.io/r/base/Control.html), `while`, `range`, and the memory of a range versus a list. The chapter’s own example values; no dataset. | Written |
| 3 | `builtin-data-structures` | Built-In Data Structures, Functions, and Files | [Ch 3](https://wesmckinney.com/book/python-builtin.html) | **Data structures and sequences** (3.1): tuples, lists, dicts, sets, `enumerate`/`zip`/`sorted`, comprehensions. The chapter’s word lists (for example grouping words by first letter, lengths of strings) as made-up data. | **Functions and files** (3.2–3.3): the chapter’s state-name cleaning functions, lambdas, generators, exceptions, then reading `segismundo.txt` (`examples/segismundo.txt`) as text and bytes, counting characters versus bytes per line. | Written |
| 4 | `numpy-basics` | NumPy Basics: Arrays and Vectorized Computation | [Ch 4](https://wesmckinney.com/book/numpy-basics.html) | **Arrays, indexing, and ufuncs** (4.1–4.4): dtypes, slicing as views, boolean indexing with the chapter’s `names` and `data` arrays, `default_rng(seed=12345)`, ufuncs, `where`, ends on the `sqrt(x^2 + y^2)` grid image. Made-up and simulated arrays. | **Random walks** (4.5–4.7): one 1,000-step walk and its first crossing of 10, then 5,000 walks at once (seed 12345), crossing-time distribution. Simulation, as in the chapter. | Written |
| 5 | `pandas-basics` | Getting Started with pandas | [Ch 5](https://wesmckinney.com/book/pandas-basics.html) | **Series, DataFrames, and essential functionality** (5.1–5.2): the chapter’s state-population Series and state/year frames, reindexing, dropping, `loc`/`iloc`, alignment, sorting and ranking. Made-up data from the chapter. | **Descriptive statistics** (5.3): returns, correlation, and covariance of the Yahoo stock data, then value counts and membership. `yahoo_price.pkl` and `yahoo_volume.pkl` (`examples/`). | Written |
| 6 | `data-loading` | Data Loading, Storage, and File Formats | [Ch 6](https://wesmckinney.com/book/accessing-data.html) | **Text formats** (6.1): `ex1.csv` to `ex7.csv`, `ex6.csv` in pieces, `example.json`, then the FDIC failed-bank table from `fdic_failed_bank_list.html`, ending on failures by year. All in `examples/`. | **Binary formats, web APIs, and databases** (6.1 XML, 6.2–6.4): the MTA `Performance_MNR.xml` (`datasets/mta_perf/`), the failed-bank table round-tripped through Parquet, Excel (`ex1.xlsx`), and SQLite, and one saved GitHub API request (pandas issues). | Written |
| 7 | `data-cleaning` | Data Cleaning and Preparation | [Ch 7](https://wesmckinney.com/book/data-cleaning.html) | **Missing data and transformation** (7.1–7.2): dropping and filling, duplicates, mapping, binning ages, outliers, sampling, on the FDIC failed-bank list (`fdic_failed_bank_list.html`, 547 banks), in place of the chapter’s MovieLens genre indicators, because MovieLens may not be redistributed (tutorial 14 downloads it instead). | **Extension types, strings, and categoricals** (7.3–7.5): nullable types, string methods and the chapter’s email regex, then categoricals, ending on the memory of 10 million labels as strings versus a categorical. Made-up data from the chapter. | Written |
| 8 | `data-wrangling` | Data Wrangling: Join, Combine, and Reshape | [Ch 8](https://wesmckinney.com/book/data-wrangling.html) | **Hierarchical indexing and combining** (8.1–8.2): MultiIndex, summaries by level, merges and concatenation, using the chapter’s frames and `macrodata.csv` indexed by year and quarter. | **Reshaping and pivoting** (8.3): `macrodata.csv` long to wide and back, as the chapter does with `realgdp`, `infl`, `unemp`. `macrodata.csv` is shipped by tutorial 1. | Written |
| 9 | `plotting-and-visualization` | Plotting and Visualization | [Ch 9](https://wesmckinney.com/book/plotting-and-visualization.html) | **The Matplotlib API** (9.1): figures and subplots, styles, ticks and legends, the annotated S&P 500 crisis plot. `spx.csv` (`examples/spx.csv`). | **Plotting with pandas and seaborn** (9.2–9.3): bar plots of party size, tip-percentage bars, histograms and density, facet grids, a regression of log-differenced `macrodata.csv` series. `tips.csv` and `macrodata.csv` from tutorial 1. | Written |
| 10 | `data-aggregation` | Data Aggregation and Group Operations | [Ch 10](https://wesmckinney.com/book/data-aggregation.html) | **GroupBy and aggregation** (10.1–10.2, with 10.5 pivot tables moved up): tip percentage by day and smoker, several functions at once, pivot tables and crosstabs. `tips.csv` from tutorial 1. | **Apply and transforms** (10.3–10.4): top tips per group, then yearly correlation of each stock with the S&P 500 and group-wise regression. `stock_px.csv` (`examples/stock_px.csv`). | Written |
| 11 | `time-series` | Time Series | [Ch 11](https://wesmckinney.com/book/time-series.html) | **Dates, ranges, periods, and time zones** (11.1–11.5): parsing, `date_range`, shifting, time zones, and a `PeriodIndex` built from `macrodata.csv` year and quarter. `macrodata.csv` from tutorial 1. | **Resampling and moving windows** (11.6–11.7): resample, rolling and exponentially weighted means, rolling correlation with SPX. `stock_px.csv` from tutorial 10. | Written |
| 12 | `modeling-libraries` | Introduction to Modeling Libraries in Python | [Ch 12](https://wesmckinney.com/book/modeling.html) | **pandas, Patsy, and statsmodels** (12.1–12.3): model matrices from a DataFrame, formulas, OLS on the chapter’s simulated data, and the simulated AR process. Simulation, as in the chapter. | **scikit-learn** (12.4): Titanic survival, median-imputed age, logistic regression, cross-validated accuracy. `train.csv` and `test.csv` (`datasets/titanic/`). | Written |
| 13 | `bitly-data` | Bitly Data from 1.USA.gov | [Ch 13.1](https://wesmckinney.com/book/data-analysis-examples.html) | **Counting time zones in pure Python** (13.1): parse the JSON lines, count time zones with dicts and `Counter`. `example.txt` (`datasets/bitly_usagov/`). | **Counting time zones with pandas** (13.1): the same counts in a DataFrame, missing and empty zones, Windows versus non-Windows agents by top time zone. Same file. | Written |
| 14 | `movielens` | MovieLens 1M Dataset | [Ch 13.2](https://wesmckinney.com/book/data-analysis-examples.html) | **Merging ratings, users, and movies** (13.2): the three tables joined, mean rating by gender for titles with 250 or more ratings. `movies.dat`, `ratings.dat`, `users.dat` (`datasets/movielens/`). | **Measuring rating disagreement** (13.2): gender gap in mean rating, standard deviation of ratings by title, genre breakdowns. Same files. | Written |
| 15 | `baby-names` | US Baby Names 1880–2010 | [Ch 13.3](https://wesmckinney.com/book/data-analysis-examples.html) | **Assembling and summarizing names** (13.3): 131 yearly files combined, births by sex and year, each name’s share, top 1,000. `yob1880.txt` to `yob2010.txt` (`datasets/babynames/`). | **Analyzing naming trends** (13.3): rising diversity of names, the last-letter revolution, names that changed from boys’ to girls’. Same files. | Written |
| 16 | `usda-food` | USDA Food Database | [Ch 13.4](https://wesmckinney.com/book/data-analysis-examples.html) | **From JSON to tables** (13.4): records to an info table and a long nutrients table, duplicates. `database.json` (`datasets/usda_food/`). | **Nutrients by food group** (13.4): median zinc and other nutrients by food group, the food highest in each nutrient. Same file. | Written |
| 17 | `fec-donations` | 2012 Federal Election Commission Database | [Ch 13.5](https://wesmckinney.com/book/data-analysis-examples.html) | **Donations by candidate and occupation** (13.5): party mapping, Obama and Romney totals by occupation and employer. `P00000001-ALL.csv` or `fec.parquet` (`datasets/fec/`). | **Bucketing donations and states** (13.5): donation-size buckets by candidate, shares by state. Same file. | Written |
| 18 | `advanced-numpy` | Advanced NumPy | [App A](https://wesmckinney.com/book/advanced-numpy.html) | **Array internals and manipulation** (A.1–A.2): dtypes and strides, reshaping, C versus Fortran order, concatenating, `tile` and `repeat`. Arrays as in the appendix. | **Broadcasting, ufuncs, and sorting** (A.3–A.6, A.9): demeaning by broadcasting, `reduce` and `accumulate`, `argsort`, `searchsorted` bucketing, timing contiguous versus strided access. Arrays and timings, as in the appendix. | Written |
| 19 | `ipython-system` | More on the IPython System | [App B](https://wesmckinney.com/book/ipython.html) | **Magics, history, and the shell** (B.1–B.4): `%run`, command history, `!` shell commands, run in a notebook-rendered `work.qmd`. Commands as in the appendix. | **Timing and profiling** (B.5–B.6): `%time`, `%timeit` of the appendix’s string-filter example, `%prun`, ending on a timing plot. Timings, as in the appendix. | Written |

## Notes for the authors of 3 to 19 (kept as the record of decisions)

- **Data is not shared.** Every tutorial ships its own copy of each data
  file in its own `data/` folder, with a line in its `data/README.txt`.
  Nothing is copied between tutorials through
  [`system.file()`](https://rdrr.io/r/base/system.file.html).
- **Yahoo pickles (5).** `yahoo_price.pkl` and `yahoo_volume.pkl` were
  pickled by a very old **pandas** and do not load in **pandas** 3
  (`No module named 'pandas.indexes'`). Done: they were converted once
  to CSV, the conversion is recorded in `data/README.txt`, and only the
  CSVs ship.
- **Network (6).** The GitHub API request in section 6.3 is made once
  and saved as JSON (guide §6, *Data from an API*). No tutorial makes a
  web request at render time.
- **Heavy data (14, 15, 16, 17).** Settled for the written tutorials,
  every row kept (formats in the project guide): `baby-names` ships a
  tar.xz of the 131 yearly files, `usda-food` the JSON gzipped, and
  `fec-donations` an xz CSV of 5 of the 16 columns. `movielens` (14)
  ships no data at all, because GroupLens forbids redistribution of
  `ratings.dat` (24 MB): students download `ml-1m.zip` from
  `https://files.grouplens.org/datasets/movielens/ml-1m.zip`.
- **Slow chunks.** Reading the large files above may be slow enough to
  need the caching arc (guide §2). Time each read before deciding.
- **Patsy (12).** **Patsy** still works with **statsmodels** but is in
  maintenance mode, with **formulaic** as its successor. Follow what
  current **statsmodels** supports, and say so in a drop.
- **IPython magics (19).** A student’s `work.qmd` with only Python
  chunks renders through Jupyter, where `%timeit` and friends work. Our
  answer chunks run through **reticulate**, where they do not. Show
  magics as `{.output}` blocks of expected output, and compute any
  plotted timings with plain Python (`timeit` module) in live chunks.
- **Numba (18).** Section A.7 needs **numba**. Add it to CI only if the
  tutorial uses it in a live chunk; otherwise cover it in a drop.
