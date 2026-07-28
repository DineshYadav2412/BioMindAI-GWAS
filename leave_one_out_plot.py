"""
Module: leave_one_out_plot.py

Purpose:
Generate a Leave-One-Out plot.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import polars as pl
from loguru import logger


def create_leave_one_out_plot(
    leave_one_out: pl.DataFrame,
    output_dir: Path = Path("reports"),
) -> Path:
    """
    Create Leave-One-Out plot.

    Parameters
    ----------
    leave_one_out : pl.DataFrame
        Output from run_leave_one_out().
    output_dir : Path
        Output directory.

    Returns
    -------
    Path
        Saved figure.
    """

    logger.info("Creating Leave-One-Out plot...")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    estimates = leave_one_out["Estimate"].to_numpy()
    lower = leave_one_out["Lower95CI"].to_numpy()
    upper = leave_one_out["Upper95CI"].to_numpy()
    removed = leave_one_out["Removed_SNP"].to_list()

    y = list(range(len(removed)))

    plt.figure(
        figsize=(9, max(6, len(removed) * 0.30))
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

    plt.yticks(
        y,
        removed,
    )

    plt.xlabel("IVW Estimate")
    plt.ylabel("Removed SNP")
    plt.title("Leave-One-Out Analysis")

    plt.grid(True)

    output_file = output_dir / "Leave_One_Out_Plot.png"

    plt.tight_layout()

    plt.savefig(
        output_file,
        dpi=300,
    )

    plt.close()

    logger.success(
        f"Leave-One-Out plot saved: {output_file}"
    )

    return output_file