
<!-- README.md is generated from README.Rmd. Edit ONLY this file if you need to make a change in README.md. But, after you edit it, you run `rmarkdown::render("README.Rmd")` in order to create the new README.md, which is the thing which is actually used. -->

# Python for Data Analysis Tutorials

<!-- badges: start -->
[![R build status](https://github.com/learnr2-tutorials/mckinney.pydata/workflows/R-CMD-check/badge.svg)](https://github.com/learnr2-tutorials/mckinney.pydata/actions)
<!-- badges: end -->

Package website: <https://learnr2-tutorials.github.io/mckinney.pydata/>

## About this package

**mckinney.pydata** is a collection of tutorials accompanying [*Python for Data Analysis*, 3rd edition](https://wesmckinney.com/book/) by Wes McKinney. Students work in Python with **pandas**, **NumPy**, and **Matplotlib**, using AI to build an analysis in their own `work.qmd` Quarto document and explaining their tables and graphics out loud. The tutorials restate the book in their own words, and use the datasets from the book's repository, [wesm/pydata-book](https://github.com/wesm/pydata-book). Built with **[learnr2](https://github.com/PPBDS/learnr2)**.

## Installation

``` r
remotes::install_github("learnr2-tutorials/mckinney.pydata", dependencies = TRUE)
```

The tutorials also need Python 3.12 or later with the packages listed in the `SystemRequirements` field of the package's DESCRIPTION file.

## Suggested paths

The book's [Navigating This Book](https://wesmckinney.com/book/preliminaries.html#navigating_book) section suggests that readers new to Python spend time on Chapters 2 and 3, which cover the language and the IPython and Jupyter tools that the rest of the book assumes, while readers who already know Python skim or skip them. NumPy comes next, then pandas, and then the data analysis chapters that apply both.

- **New to Python:** the tutorials in order, starting with *Preliminaries* and *Python Language Basics, IPython, and Jupyter Notebooks*.
- **Already know Python:** *Preliminaries*, then the tutorials from Chapter 4 on.

No tutorial requires setup from an earlier one. Data files that several tutorials share are downloaded from the tutorial that ships them, so any path works.

## Tutorials

``` r
learnr2::run_tutorial(name = "preliminaries", package = "mckinney.pydata")
```

- *Preliminaries* ("preliminaries"). Chapter 1.
- *Python Language Basics, IPython, and Jupyter Notebooks* ("python-basics"). Chapter 2.
