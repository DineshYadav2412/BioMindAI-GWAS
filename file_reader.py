"""
Module: file_reader.py

Purpose:
Read GWAS summary statistics files into a Polars DataFrame.
"""

from pathlib import Path

import polars as pl
from loguru import logger

from tools.encoding_detector import detect_encoding
from tools.separator_detector import detect_separator

SCHEMA_INFERENCE_ROWS = 1000


def read_gwas_file(file_path: Path) -> pl.DataFrame:
    """
    Read a GWAS summary statistics file.

    Parameters
    ----------
    file_path : Path
        Path to the GWAS summary statistics file.

    Returns
    -------
    pl.DataFrame
        GWAS data as a Polars DataFrame.
    """

    try:

        logger.info(f"Input file : {file_path}")

        # Detect file encoding
        encoding = detect_encoding(file_path)

        # Detect separator
        separator = detect_separator(file_path, encoding)

        logger.info(f"Encoding  : {encoding}")
        logger.info(f"Separator : {repr(separator)}")

        # ASCII is a subset of UTF-8
        if encoding.lower() == "ascii":
            encoding = "utf8"

        # Read the file
        df = pl.read_csv(
            source=str(file_path),
            separator=separator,
            encoding="utf8-lossy",
            infer_schema_length=SCHEMA_INFERENCE_ROWS,
            ignore_errors=False,
            low_memory=True,
        )

        logger.info(f"Rows    : {df.height:,}")
        logger.info(f"Columns : {df.width}")

        logger.success("GWAS file loaded successfully.")

        return df

    except Exception as error:

        logger.exception(error)
        raise