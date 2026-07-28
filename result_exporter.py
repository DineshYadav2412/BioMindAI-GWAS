"""
Module: result_exporter.py

Purpose:
Export all MR analysis results.
"""

from pathlib import Path

import polars as pl
from loguru import logger


def export_results(
    output_dir: Path,
    harmonized: pl.DataFrame,
    strong_instruments: pl.DataFrame,
    single_snp: pl.DataFrame,
    leave_one_out: pl.DataFrame,
    ivw: dict,
    egger: dict,
    heterogeneity: dict,
    pleiotropy: dict,
    weighted_median: dict,
    weighted_mode: dict,
) -> None:
    """
    Save all MR results.

    Parameters
    ----------
    output_dir : Path
        Output directory.
    """

    logger.info("Exporting MR results...")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    # ---------------------------------------------
    # Data Tables
    # ---------------------------------------------

    harmonized.write_csv(
        output_dir / "Harmonized_Data.csv"
    )

    strong_instruments.write_csv(
        output_dir / "Strong_Instruments.csv"
    )

    single_snp.write_csv(
        output_dir / "Single_SNP_Results.csv"
    )

    leave_one_out.write_csv(
        output_dir / "Leave_One_Out.csv"
    )

    # ---------------------------------------------
    # Summary Results
    # ---------------------------------------------

    summaries = {
        "IVW_Result.csv": ivw,
        "MR_Egger.csv": egger,
        "Heterogeneity.csv": heterogeneity,
        "Pleiotropy.csv": pleiotropy,
        "Weighted_Median.csv": weighted_median,
        "Weighted_Mode.csv": weighted_mode,
    }

    for filename, result in summaries.items():
        pl.DataFrame([result]).write_csv(
            output_dir / filename
        )

    logger.success(
        f"Results exported to {output_dir}"
    )