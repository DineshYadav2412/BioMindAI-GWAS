"""
Module: scatter_plot.py

Purpose:
Generate a Mendelian Randomization scatter plot.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import polars as pl
from loguru import logger


def create_scatter_plot(
    harmonized: pl.DataFrame,
    ivw_beta: float,
    output_dir: Path = Path("reports"),
) -> Path:
    """
    Create an MR scatter plot.

    Parameters
    ----------
    harmonized : pl.DataFrame
        Harmonized dataset.
    ivw_beta : float
        IVW causal estimate.
    output_dir : Path
        Directory to save the figure.

    Returns
    -------
    Path
        Path to the saved image.
    """

    logger.info("Creating scatter plot...")

    output_dir.mkdir(parents=True, exist_ok=True)

    x = harmonized["BETA"].to_numpy()
    y = harmonized["BETA_outcome"].to_numpy()

    plt.figure(figsize=(8, 6))

    plt.scatter(
        x,
        y,
        alpha=0.7,
        label="SNPs",
    )

    x_line = [x.min(), x.max()]
    y_line = [ivw_beta * value for value in x_line]

    plt.plot(
        x_line,
        y_line,
        linewidth=2,
        label="IVW",
    )

    plt.xlabel("SNP Effect on Exposure")
    plt.ylabel("SNP Effect on Outcome")
    plt.title("Mendelian Randomization Scatter Plot")
    plt.grid(True)
    plt.legend()

    output_file = output_dir / "MR_Scatter_Plot.png"

    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.close()

    logger.success(f"Scatter plot saved to {output_file}")

    return output_file