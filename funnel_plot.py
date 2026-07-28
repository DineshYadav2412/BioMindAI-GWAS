"""
Module: funnel_plot.py

Purpose:
Generate a Funnel Plot for Mendelian Randomization.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import polars as pl
from loguru import logger


def create_funnel_plot(
    single_snp: pl.DataFrame,
    output_dir: Path = Path("reports"),
) -> Path:
    """
    Generate a Funnel Plot.

    Parameters
    ----------
    single_snp : pl.DataFrame
        Output from run_single_snp().
    output_dir : Path
        Directory to save plot.

    Returns
    -------
    Path
        Saved image path.
    """

    logger.info("Creating Funnel Plot...")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    estimate = single_snp["Estimate"].to_numpy()
    se = single_snp["SE"].to_numpy()

    precision = 1 / se

    plt.figure(figsize=(7, 8))

    plt.scatter(
        estimate,
        precision,
        alpha=0.7,
    )

    plt.axvline(
        x=0,
        linestyle="--",
        linewidth=1,
    )

    plt.xlabel("MR Estimate")
    plt.ylabel("Precision (1 / SE)")
    plt.title("MR Funnel Plot")

    plt.grid(True)

    output_file = output_dir / "Funnel_Plot.png"

    plt.tight_layout()
    plt.savefig(
        output_file,
        dpi=300,
    )

    plt.close()

    logger.success(
        f"Funnel plot saved: {output_file}"
    )

    return output_file