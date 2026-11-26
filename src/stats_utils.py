"""Reusable helpers for hypothesis tests and effect sizes."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


# ---------------------------------------------------------------------------
# Two-group (A/B) comparisons
# ---------------------------------------------------------------------------

def cohens_d(a: np.ndarray, b: np.ndarray) -> float:
    """Cohen's d using the pooled standard deviation."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    na, nb = len(a), len(b)
    pooled = np.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))
    return (a.mean() - b.mean()) / pooled


def welch_test(a, b) -> dict:
    """Welch's t-test (unequal variances) plus Cohen's d and a 95% CI for the mean difference."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    res = stats.ttest_ind(a, b, equal_var=False)
    ci = res.confidence_interval(0.95)
    return {
        "mean_a": a.mean(),
        "mean_b": b.mean(),
        "diff": a.mean() - b.mean(),
        "ci_low": ci.low,
        "ci_high": ci.high,
        "t": res.statistic,
        "df": res.df,
        "p_value": res.pvalue,
        "cohens_d": cohens_d(a, b),
    }


def permutation_test_diff_means(a, b, n_resamples: int = 10_000, seed: int = 0) -> dict:
    """Two-sided permutation test for a difference in means."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    res = stats.permutation_test(
        (a, b),
        lambda x, y: np.mean(x) - np.mean(y),
        permutation_type="independent",
        n_resamples=n_resamples,
        alternative="two-sided",
        random_state=seed,
    )
    return {"observed_diff": res.statistic, "p_value": res.pvalue, "null_distribution": res.null_distribution}


# ---------------------------------------------------------------------------
# Categorical associations
# ---------------------------------------------------------------------------

def cramers_v(table: pd.DataFrame | np.ndarray) -> float:
    """Cramér's V (no bias correction) for an r x c contingency table."""
    table = np.asarray(table)
    chi2 = stats.chi2_contingency(table, correction=False)[0]
    n = table.sum()
    r, c = table.shape
    return np.sqrt(chi2 / (n * (min(r, c) - 1)))


def chi2_or_fisher(table: pd.DataFrame | np.ndarray, min_expected: float = 5.0) -> dict:
    """Chi-square test of independence; falls back to Fisher's exact test for 2x2 tables
    when any expected count is below `min_expected`."""
    table = np.asarray(table)
    chi2, p, dof, expected = stats.chi2_contingency(table, correction=False)
    small = (expected < min_expected).any()
    out = {
        "test": "chi2",
        "statistic": chi2,
        "dof": dof,
        "p_value": p,
        "min_expected": expected.min(),
        "cramers_v": cramers_v(table),
    }
    if small and table.shape == (2, 2):
        odds, p_f = stats.fisher_exact(table)
        out.update(test="fisher_exact", statistic=odds, dof=None, p_value=p_f)
    elif small:
        out["warning"] = "Some expected counts < 5; consider merging categories."
    return out


def adjust_pvalues(pvals, method: str = "fdr_bh") -> np.ndarray:
    """Multiple-testing correction: 'bonferroni' or 'fdr_bh' (Benjamini–Hochberg)."""
    p = np.asarray(pvals, float)
    if method == "bonferroni":
        return np.minimum(p * len(p), 1.0)
    if method == "fdr_bh":
        return stats.false_discovery_control(p, method="bh")
    raise ValueError(f"Unknown method: {method}")


# ---------------------------------------------------------------------------
# Goodness of fit
# ---------------------------------------------------------------------------

def poisson_gof(counts, min_expected: float = 5.0) -> dict:
    """Chi-square goodness-of-fit of interval counts to a Poisson with estimated mean.
    Tail categories are merged so every expected count is >= `min_expected`."""
    counts = np.asarray(counts, int)
    lam = counts.mean()
    n = len(counts)
    k_max = counts.max()

    observed = np.bincount(counts, minlength=k_max + 1).astype(float)
    probs = stats.poisson.pmf(np.arange(k_max + 1), lam)
    probs[-1] += stats.poisson.sf(k_max, lam)  # last bin absorbs the upper tail
    expected = n * probs

    # merge bins from the right, then the left, until all expected >= min_expected
    obs, exp = list(observed), list(expected)
    while len(exp) > 1 and exp[-1] < min_expected:
        exp[-2] += exp.pop(); obs[-2] += obs.pop()
    while len(exp) > 1 and exp[0] < min_expected:
        exp[1] += exp.pop(0); obs[1] += obs.pop(0)

    obs, exp = np.array(obs), np.array(exp)
    chi2 = ((obs - exp) ** 2 / exp).sum()
    dof = len(obs) - 1 - 1  # minus 1 for the estimated lambda
    return {"lambda": lam, "chi2": chi2, "dof": dof, "p_value": stats.chi2.sf(chi2, dof),
            "observed": obs, "expected": exp}
