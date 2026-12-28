# Project guide: mckinney.pydata

`mckinney.pydata` is a learnr2 tutorial package for *Python for Data
Analysis*, 3rd edition, by Wes McKinney. Students work in Python. There
is one tutorial per chapter, except Chapter 13, which becomes five, and
the two appendices, which are included.
[`PLAN.md`](https://learnr2-tutorials.github.io/mckinney.pydata/PLAN.md)
lists every tutorial, with its topics and data.

## Read first: making-tutorials

The rules for every tutorial live in
**[learnr2-tutorials/making-tutorials](https://github.com/learnr2-tutorials/making-tutorials)**:
its
[guide](https://github.com/learnr2-tutorials/making-tutorials/blob/main/guide.md),
its [style
rules](https://github.com/learnr2-tutorials/making-tutorials/blob/main/style.md),
and
[`philosophy.md`](https://github.com/learnr2-tutorials/making-tutorials/blob/main/philosophy.md).
They are the default contract and win wherever this file is silent. This
file says only what is specific to this package: the source, what the
guide leaves to the project, and the departures. `CLAUDE.md` only
imports it. Both, and `PLAN.md`, are build-ignored.

## The source

**[*Python for Data Analysis*, 3rd
edition](https://wesmckinney.com/book/)** by Wes McKinney (O’Reilly,
August 2022; the open-access web edition was updated for **pandas**
2.0.0 on 12 April 2023). Each chapter is a page at
`https://wesmckinney.com/book/<page>.html`:

| Chapter | Page |
|----|----|
| 1 Preliminaries | `preliminaries` |
| 2 Python Language Basics, IPython, and Jupyter Notebooks | `python-basics` |
| 3 Built-In Data Structures, Functions, and Files | `python-builtin` |
| 4 NumPy Basics: Arrays and Vectorized Computation | `numpy-basics` |
| 5 Getting Started with pandas | `pandas-basics` |
| 6 Data Loading, Storage, and File Formats | `accessing-data` |
| 7 Data Cleaning and Preparation | `data-cleaning` |
| 8 Data Wrangling: Join, Combine, and Reshape | `data-wrangling` |
| 9 Plotting and Visualization | `plotting-and-visualization` |
| 10 Data Aggregation and Group Operations | `data-aggregation` |
| 11 Time Series | `time-series` |
| 12 Introduction to Modeling Libraries in Python | `modeling` |
| 13 Data Analysis Examples | `data-analysis-examples` |
| Appendix A Advanced NumPy | `advanced-numpy` |
| Appendix B More on the IPython System | `ipython` |

The book’s text is not public as source files. Its code notebooks
(`ch02.ipynb` to `ch13.ipynb`, `appa.ipynb`, `appb.ipynb`; Chapter 1 has
none) and its data are in
**[wesm/pydata-book](https://github.com/wesm/pydata-book)**, branch
`3rd-edition`, in `examples/` (small files) and `datasets/` (larger
ones).

### License: all rights reserved, so we restate

Read on the book’s site on 27 December 2026:

- The landing page,
  [wesmckinney.com/book](https://wesmckinney.com/book/), says “In
  general, the content from this website may not be copied or
  reproduced,” that “The code examples are MIT-licensed,” and ends
  “Copyright 2023, Wes McKinney. All Rights Reserved.” Every chapter
  page repeats that the content may not be copied or reproduced.
- The repository’s `COPYING` file is the MIT license, “Copyright (c)
  2022 Wes McKinney,” for the code examples. Its README says the same of
  “the code in this repository, including all code samples in the
  notebooks.”

So the text is **all rights reserved** and the guide’s ***restate***
rules apply (guide §7, *The source’s license*):

- Restate each chapter’s points **in our own words**. Copy no sentences
  and no figures. A short quotation, in quotation marks and attributed,
  is fine where the exact wording matters, but use one rarely.
- **No acknowledgment paragraph.** The Introduction’s first sentence
  links the chapter and the book, and the Summary repeats that link.
  Unlike `vanderplas.handbook` (CC BY-NC-ND), there are no verbatim book
  sentences and no “Many sentences in this tutorial…” line. The tests
  check that every tutorial links `https://wesmckinney.com/book/`, that
  none claims copied sentences, and that none includes an `images/fig-*`
  book figure.
- **Code and data are MIT.** Our answer code may follow the book’s code
  closely, and the datasets ship in the package with their provenance in
  each `data/README.txt`.

**Check every tutorial with `tools/overlap.py`.** Download the chapter
page and extract its text, outside the package (the book’s text must
never be committed):

``` bash
mkdir -p ../sources/mckinney.pydata
curl -sL https://wesmckinney.com/book/<page>.html -o ../sources/mckinney.pydata/<page>.html
python3 -I tools/chapter_text.py ../sources/mckinney.pydata/<page>.html ../sources/mckinney.pydata/<page>.txt
python3 tools/overlap.py inst/tutorials/<slug>/<slug>.qmd ../sources/mckinney.pydata/<page>.txt
```

It lists every run of eight or more words that the tutorial’s prose
shares with the chapter, ignoring code chunks. Rewrite every run marked
`COPIED`. A run that is only a list of the chapter’s example values,
such as `1 2 0 4 6 5 2 1`, is data, not prose, and may stay. Run it once
more with a run length of 6 (`... <page>.txt 6`) and reword any whole
clause it finds. The written tutorials pass at 8, and at 6 only example
values and common technical phrases remain.

## Language and versions

**Python.** Students write Python in `work.qmd`, which Quarto renders
with Jupyter. Our answer chunks are `{python}` chunks run through
**reticulate** (guide §1, *R or Python*). The tutorials were written and
their numbers computed with:

|            | Version |
|------------|---------|
| Python     | 3.12.13 |
| NumPy      | 2.5.5   |
| pandas     | 3.1.2   |
| Matplotlib | 3.11.2  |

CI (`.github/workflows/R-CMD-check.yaml`) installs the latest releases
on Python 3.12. The DESCRIPTION `SystemRequirements` field lists every
Python package the plan needs. A tutorial that needs another one adds it
to both the workflow’s `pip install` line and `SystemRequirements`.

**The book’s versions are older.** The book used Python 3.10 and was
updated for **pandas** 2.0 (its repository pins `pandas==2.0.3`). Follow
current behavior (guide §7, *Not its outdated code*). Differences met so
far, and likely ones. The departures the written tutorials make from the
book’s code and output, as their drops say:

- `preliminaries`: a text column has the type `str`, where the book
  shows `object`.
- `pandas-basics`: chained assignment such as `frame["pop"][0] = 1` no
  longer changes `frame`; use `frame.loc[0, "pop"] = 1`. The Yahoo
  pickles do not load, so the files are CSV.
- `data-cleaning`: `str` instead of `object` for text in a mixed frame,
  and a missing string compared with `str.contains` gives `False` where
  the book shows `NaN`. A categorical of 10 million labels takes far
  less memory than the book’s object strings, because the text type is
  built on **pyarrow**.
- `data-wrangling`: an outer join sorts the result by key.
- `time-series`: parsed dates are `datetime64[us]`, where the book’s
  older output shows nanoseconds.

Also met:

- **pandas 3 text columns** have the type `str`, where the book shows
  `object`. A drop in `preliminaries` points this out.
- **pandas 3 copy-on-write**: chained assignment such as
  `df["a"][0] = 1` no longer changes `df`. Use `df.loc[0, "a"] = 1`.
- **Old pickles**: the book’s `yahoo_price.pkl` and `yahoo_volume.pkl`
  do not load in **pandas** 3, so `pandas-basics` ships them as CSV.
  `data-loading` says so in a drop.
- Use `np.random.default_rng(seed)`, as the 3rd edition does, never the
  legacy `np.random.seed()`.

## What this package sets

- **Package name.** `mckinney.pydata`: the author’s surname and the
  book’s short name (*PyData*), distinct from `vanderplas.handbook`.
- **Reference tutorial:** `inst/tutorials/preliminaries/`. Copy its
  YAML, setup chunks, Introduction, commit and Summary exercises, plot
  finishing, and voice questions. `python-basics` is the model for a
  chapter with no dataset.
- **Topic model.** Each chapter’s sections, in order, merged into two
  topics (guide §7). `PLAN.md` gives each tutorial’s two topics and
  their data.
- **Voice questions: exactly three per tutorial**, each its own
  exercise, with
  `allow_audio = TRUE, allow_text = FALSE, max_seconds = 45`: “Describe
  what this graphic shows.” after each topic’s finished plot, and one
  “In your own words, what is …?” right after the drop that answers it.
  Never “why”. The tests count them.
- **Length.** 25 to 35 exercises, counting the Introduction and Summary
  (`preliminaries` has 29, `python-basics` 31).
- **Prompts** state the goal in plain words, in about 40 words or fewer,
  with no function names, argument values, or rounding rules, except
  values the student needs to land on our numbers (a seed, a size, a
  cutoff, a name used later, “two decimal places” for a printed
  sentence). Import lines in the Introduction are the routine exception.
- **Knowledge drops** are at most two sentences, with no semicolons,
  exclamation marks, rhetorical questions, road signs, or numbers in
  backticks.
- **Answer chunks are self-contained.** Each one re-reads its data and
  rebuilds what it needs, as the student’s working chunk does, so its
  code is what the student would write. The hidden `setup-py` chunk
  holds only imports.
- **Errors in answers.** An uncaught error stops a render, so an
  exercise that shows Python’s error message catches it with
  `try`/`except` and prints it (`python-basics`, exercises 6 and 7).
- **Prompts never ask for IPython syntax** (`?`, `%timeit`) in a live
  answer chunk, because **reticulate** cannot run it. Mention it in a
  drop, or show it in a `{.output}` block.

### The plot-finishing convention

Every topic ends with a **Matplotlib** plot built in one exercise and
finished in the next. The finishing prompt asks for the title, a
subtitle stating the main finding, axis labels with units, a caption
naming the source, a light grid, and no top or right spines. Our
finished answer uses:

``` python
fig, ax = plt.subplots(figsize=(7, 4.5))
# ... draw ...
fig.suptitle("Title in Title Case", fontweight="bold")         # title
ax.set_title("The takeaway, in a sentence", fontsize=10)       # subtitle
ax.set_xlabel("Readable label (units)")
ax.set_ylabel("Readable label (units)")
ax.yaxis.set_major_formatter("${x:,.0f}")                      # or "{x:.0f}%"
ax.spines[["top", "right"]].set_visible(False)
ax.grid(True, alpha=0.3)
fig.text(0.01, 0.01, "Source: <file> from Python for Data Analysis, 3rd edition (<n or years>)", fontsize=8)
fig.tight_layout(rect=[0, 0.03, 1, 1])
plt.show()
```

- Tick labels use a format string passed to `set_major_formatter()`, so
  the answer needs no extra import.
- `figsize` lives in the code, where the student sees it, never in a
  hidden `#| fig-width:` (the tests forbid that).
- The rough plot before it uses the defaults, with raw column names.
- **pandas** plotting methods (`df.plot.bar()`) are fine, since they
  draw with **Matplotlib**. **seaborn** waits for Chapter 9.
- Keep a subtitle short enough to fit at `figsize=(7, 4.5)`, about 90
  characters at `fontsize=10`.

## Data

Most data come from the book’s repository (MIT), with one exception,
`movielens`, described below. A few files are public data from another
body, named in the tutorial’s `data/README.txt` and in
`inst/COPYRIGHTS`. **Every tutorial ships its own copy of each data file
it uses, in its own `data/` folder**, with a line in its
`data/README.txt` giving the source path and what the file holds. With
one exception, nothing is shared between tutorials through
[`system.file()`](https://rdrr.io/r/base/system.file.html), and each
tutorial’s download prompt points at its own files. The exception is
`ipython-system`, which takes `macrodata.csv` from `preliminaries`, both
in its setup chunk
([`system.file()`](https://rdrr.io/r/base/system.file.html)) and in its
download address. The tests allow this, so the “Shared” lines in
`preliminaries/data/README.txt` stay. A copy that is identical to
another tutorial’s says so in its README line. `PLAN.md` lists each
tutorial’s data.

### Large data

The large datasets keep every row and ship compressed, so each
tutorial’s data stay under 5 MB:

| Tutorial | File | Format |
|----|----|----|
| `baby-names` | `babynames.tar.xz` | The 131 yearly files `yob1880.txt` to `yob2010.txt` byte for byte, plus the SSA’s `NationalReadMe.pdf`, in one xz-compressed tar archive (4.7 MB). `tarfile` reads them without unpacking. |
| `usda-food` | `database.json.gz` | The repository’s 31 MB `database.json` byte for byte, gzipped (1.5 MB). `gzip` and `json` read it. |
| `fec-donations` | `fec.csv.xz` | All 1,001,731 rows in the original order, but 5 of the 16 columns (candidate, state, employer, occupation, amount), as an xz-compressed CSV (4.5 MB). Pandas reads it directly. |
| `pandas-basics` | `yahoo_price.csv`, `yahoo_volume.csv` | The book’s Yahoo pickles, which **pandas** 3 cannot load, converted once to CSV with **pandas** 2.2.3, every row and column kept. |

### MovieLens

The chapter 7 example data, MovieLens `movies.dat`, may not be
redistributed (GroupLens requires permission), so `data-cleaning` uses
the FDIC failed-bank list, `fdic_failed_bank_list.html`, in its place
for the same techniques.

`movielens` (14) ships no data folder. It is the exception to “all data
come from the book’s repository” and to the rule against depending on a
third-party address at render time: students download `ml-1m.zip` from
`https://files.grouplens.org/datasets/movielens/ml-1m.zip`, and our
render downloads it into a temporary directory. **Rendering it needs
network access to `files.grouplens.org`.** The GroupLens certificate
chains to a root that the GitHub runners do not trust, so the setup
chunk falls back to a download without the certificate check and then
stops unless the file’s SHA-256 matches the value written in the chunk.
Rendering needs R 4.5 or later for
[`tools::sha256sum()`](https://rdrr.io/r/tools/sha256sum.html).

## Departures from the guide and style rules

- **`work.qmd` instead of `analysis.qmd`** (guide §2, §4, §5). As in
  `vanderplas.handbook` and `PPBDS/techne.tutorials`, the student’s file
  is `work.qmd` (`work.html`, `work_files` in `.gitignore`, `work.qmd`
  on GitHub, `quarto publish gh-pages work.qmd`). The tests check it.
- **Chapter 13 becomes five tutorials, and the appendices are included**
  (guide §7, *One tutorial per chapter*). Chapter 13 is five unrelated
  analyses of five datasets, so each section is a tutorial (orderings 13
  to 17). The appendices follow (18, 19). From 13 on, `ordering` is not
  the chapter number.
- **Chapter 1 uses data the chapter does not** (guide §7, *Its data*).
  The chapter has no dataset and no code, but it describes the book’s
  data and the libraries. Its tutorial uses two of the book’s own files,
  `tips.csv` and `macrodata.csv`, which later chapters analyze, rather
  than invented data.
- **Exactly three voice questions** (guide §3 says “about three”). A
  project setting, enforced by the tests.

Not departures, recorded so no one adds them as such: using Python
counterparts (guide §1 table), working the chapter’s own made-up values
in a chapter with no dataset, as `python-basics` does (guide §7, *Its
kind of exercise*), and skipping the Introduction’s `data/` step in a
tutorial that downloads nothing (guide §4).
