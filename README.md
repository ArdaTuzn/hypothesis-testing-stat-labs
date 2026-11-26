# Hypothesis Testing Case Studies — Stat Labs Datasets

Applied hypothesis testing on real-world datasets from *Stat Labs: Mathematical Statistics Through Applications* (Nolan & Speed, 2000).
Each analysis starts from a concrete question, states hypotheses, checks assumptions, and interprets results — not just p-values.

**Author:** Arda Tuzun · MS in Data Science, University of Chicago

---

## Analyses

| # | Dataset | Question | Test(s) | Status |
|---|---------|----------|---------|--------|
| 01 | Down Syndrome in Genetically Altered Mice | Does carrying extra chromosome-21 DNA change body weight? Does the effect depend on the DNA fragment? | Welch t-test, permutation test, two-way ANOVA (DNA × tg), ANCOVA (age, sex) | 🚧 In progress |
| 02 | Video Game Survey | Are attitudes toward video games associated with sex, math attitude, or how busy students are? | χ² test of independence, Fisher's exact test, Cramér's V, Benjamini–Hochberg correction | 🚧 In progress |
| 03 | Palindromes in CMV DNA | Are palindromes scattered uniformly at random along the genome, or do they cluster? | χ² goodness-of-fit (Poisson), Kolmogorov–Smirnov (exponential spacings) | 🚧 In progress |

## Key Findings

> _Fill in as each analysis is completed — 1–2 sentences + a figure each._

1. **Mice:** …
2. **Video games:** …
3. **CMV:** …

<!-- ![example figure](figures/01_weight_by_tg.png) -->

## Methodology

Every notebook follows the same structure:

1. **Question** — plain-language research question
2. **Data** — source, variables, cleaning (missing codes like `9`, `99`, `999`)
3. **EDA** — distributions and group summaries
4. **Hypotheses** — formal H₀ / H₁, significance level α = 0.05
5. **Assumptions** — normality, equal variance, expected cell counts, independence
6. **Test** — chosen test and *why*; a non-parametric / permutation check where useful
7. **Effect size** — Cohen's d, Cramér's V, η², etc.
8. **Interpretation & limitations** — what the result does and does not imply (e.g., observational vs. experimental data)

## Repository Structure

```
hypothesis-testing-stat-labs/
├── data/
│   ├── raw/            # original Stat Labs files (see data/README.md)
│   └── processed/      # cleaned data produced by the notebooks
├── notebooks/
│   ├── 01_down_syndrome_mice_ab_test.ipynb
│   ├── 02_video_games_categorical.ipynb
│   └── 03_cmv_palindromes_goodness_of_fit.ipynb
├── src/
│   └── stats_utils.py  # reusable test + effect-size helpers
├── figures/            # exported plots used in this README
├── requirements.txt
└── README.md
```

## Reproducing

```bash
git clone https://github.com/<your-username>/hypothesis-testing-stat-labs.git
cd hypothesis-testing-stat-labs
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# put the raw data files in data/raw/ (see data/README.md)
jupyter lab
```

## Data Source

Nolan, D. & Speed, T. (2000). *Stat Labs: Mathematical Statistics Through Applications*. Springer.
Datasets are distributed by the authors for educational use; see `data/README.md` for details.

## License

Code: MIT (see `LICENSE`). Data remains the property of its original authors.
