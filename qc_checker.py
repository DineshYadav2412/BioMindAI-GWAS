"""
Module: qc_checker.py

Purpose:
Perform quality control checks on GWAS summary statistics.
"""

import polars as pl
from loguru import logger


def run_qc(df: pl.DataFrame) -> dict:
    """
    Perform quality control checks.

    Parameters
    ----------
    df : pl.DataFrame
        Standardized GWAS dataframe.

    Returns
    -------
    dict
        QC summary.
    """

    try:

        report = {}

        report["rows"] = df.height

        report["columns"] = df.width

        report["duplicate_rows"] = (
            df.height - df.unique().height
        )

        report["missing_values"] = {}

        important_columns = [
            "SNP",
            "BETA",
            "SE",
            "P",
        ]

        for column in important_columns:

            if column not in df.columns:
                continue

            missing = df[column].null_count()

            report["missing_values"][column] = missing

        logger.info("Missing Values:")

        for column, count in report["missing_values"].items():
            logger.info(f"  {column}: {count}")

        report["invalid_p_values"] = 0

        if "P" in df.columns:

            invalid_p = df.filter(
                (pl.col("P") < 0) |
                (pl.col("P") > 1)
            ).height

            report["invalid_p_values"] = invalid_p

        logger.info(
            f"Invalid P-values: {report['invalid_p_values']}"
        )

        report["status"] = "PASS"

        if (
            report["duplicate_rows"] > 0
            or report["invalid_p_values"] > 0
        ):

            report["status"] = "FAIL"

        logger.info(
            f"QC Status: {report['status']}"
        )

        return report

    except Exception as error:

        logger.exception(error)

        raise