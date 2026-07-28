"""
Module: forest_plot.py

Purpose:
Generate a forest plot for Single SNP Mendelian Randomization results.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import polars as pl
from loguru import logger


def create_forest_plot(
    single_snp: pl.DataFrame,
    ivw_beta: float,
    output_dir: Path = Path("reports"),
) -> Path:
    """
    Generate a forest plot.

    Parameters
    ----------
    single_snp : pl.DataFrame
        Output from run_single_snp().
    ivw_beta : float
        Overall IVW estimate.
    output_dir : Path
        Directory for saving the plot.

    Returns
    -------
    Path
        Saved figure path.
    """

    logger.info("Creating forest plot...")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    estimates = single_snp["Estimate"].to_numpy()
    lower = single_snp["Lower95CI"].to_numpy()
    upper = single_snp["Upper95CI"].to_numpy()
    snps = single_snp["SNP"].to_list()

    y = list(range(len(snps)))

    plt.figure(
        figsize=(9, max(6, len(snps) * 0.30))
    )

    plt.errorbar(
        estimates,
        y,
        xerr=[
            estimates - lower,
            upper - estimates,
        ],
        fmt="o",
        capsize=3,
    )

    plt.axvline(
        x=0,
        linestyle="--",
        linewidth=1,
    )

    plt.axvline(
        x=ivw_beta,
        linestyle="-",
        linewidth=2,
        label="IVW Estimate",
    )

    plt.yticks(
        y,
        snps,
    )

    plt.xlabel("Causal Effect")
    plt.ylabel("SNP")
    plt.title("Single SNP Forest Plot")

    plt.legend()

    plt.tight_layout()

    output_file = output_dir / "Forest_Plot.png"

    plt.savefig(
        output_file,
        dpi=300,
    )

    plt.close()

    logger.success(
        f"Forest plot saved: {output_file}"
    )

    return output_file