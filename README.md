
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

- **New to Python:** the tutorials in order, starting with *Preliminaries* and *Python Language Basics, IPython, and Jupyter Notebooks*, then *Built-In Data Structures, Functions, and Files*.
- **Already know Python:** *Preliminaries*, then *NumPy Basics* and *Getting Started with pandas*, then the rest in order.
- **Only want the data analysis examples:** *Getting Started with pandas* first, then *Data Loading, Storage, and File Formats* and *Data Cleaning and Preparation*, and then any of *Bitly Data from 1.USA.gov*, *US Baby Names 1880–2010*, *USDA Food Database*, and *2012 Federal Election Commission Database*. They are independent of one another.

No tutorial requires setup from an earlier one. Each ships its own copy of its data files, so any path works, with one exception: *MovieLens 1M Dataset* ships no data, because GroupLens does not allow redistribution, so students download it from GroupLens and rendering it needs network access. A few tutorials do refer back to an earlier one, and it helps to have done that one first:

- *Data Cleaning and Preparation* refers to *Data Loading, Storage, and File Formats*, whose saved FDIC failed-bank page it uses again.
- *Data Wrangling: Join, Combine, and Reshape* refers to *Data Cleaning and Preparation*, for the nullable `Int64` type.
- *More on the IPython System* refers to *Preliminaries*, which first explored the quarterly economic data it times, and takes its copy of `macrodata.csv` from it.

Beyond those, each tutorial assumes the book's earlier chapters, in order: pandas (*Getting Started with pandas*) before every tutorial from *Data Loading, Storage, and File Formats* on, and NumPy (*NumPy Basics*) before *Advanced NumPy*.

## Tutorials

``` r
learnr2::run_tutorial(name = "preliminaries", package = "mckinney.pydata")
```

- *Preliminaries* ("preliminaries"). [Chapter 1](https://wesmckinney.com/book/preliminaries.html).
- *Python Language Basics, IPython, and Jupyter Notebooks* ("python-basics"). [Chapter 2](https://wesmckinney.com/book/python-basics.html).
- *Built-In Data Structures, Functions, and Files* ("builtin-data-structures"). [Chapter 3](https://wesmckinney.com/book/python-builtin.html).
- *NumPy Basics: Arrays and Vectorized Computation* ("numpy-basics"). [Chapter 4](https://wesmckinney.com/book/numpy-basics.html).
- *Getting Started with pandas* ("pandas-basics"). [Chapter 5](https://wesmckinney.com/book/pandas-basics.html).
- *Data Loading, Storage, and File Formats* ("data-loading"). [Chapter 6](https://wesmckinney.com/book/accessing-data.html).
- *Data Cleaning and Preparation* ("data-cleaning"). [Chapter 7](https://wesmckinney.com/book/data-cleaning.html).
- *Data Wrangling: Join, Combine, and Reshape* ("data-wrangling"). [Chapter 8](https://wesmckinney.com/book/data-wrangling.html).
- *Plotting and Visualization* ("plotting-and-visualization"). [Chapter 9](https://wesmckinney.com/book/plotting-and-visualization.html).
- *Data Aggregation and Group Operations* ("data-aggregation"). [Chapter 10](https://wesmckinney.com/book/data-aggregation.html).
- *Time Series* ("time-series"). [Chapter 11](https://wesmckinney.com/book/time-series.html).
- *Introduction to Modeling Libraries in Python* ("modeling-libraries"). [Chapter 12](https://wesmckinney.com/book/modeling.html).
- *Bitly Data from 1.USA.gov* ("bitly-data"). [Chapter 13, Section 13.1](https://wesmckinney.com/book/data-analysis-examples.html).
- *MovieLens 1M Dataset* ("movielens"). [Chapter 13, Section 13.2](https://wesmckinney.com/book/data-analysis-examples.html).
- *US Baby Names 1880–2010* ("baby-names"). [Chapter 13, Section 13.3](https://wesmckinney.com/book/data-analysis-examples.html).
- *USDA Food Database* ("usda-food"). [Chapter 13, Section 13.4](https://wesmckinney.com/book/data-analysis-examples.html).
- *2012 Federal Election Commission Database* ("fec-donations"). [Chapter 13, Section 13.5](https://wesmckinney.com/book/data-analysis-examples.html).
- *Advanced NumPy* ("advanced-numpy"). [Appendix A](https://wesmckinney.com/book/advanced-numpy.html).
- *More on the IPython System* ("ipython-system"). [Appendix B](https://wesmckinney.com/book/ipython.html).
