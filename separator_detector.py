"""
Module: separator_detector.py

Purpose:
Detect the delimiter used in GWAS summary statistics files.
"""

from pathlib import Path
from itertools import islice
import csv
import gzip

from loguru import logger

SAMPLE_LINES = 20


def detect_separator(file_path: Path, encoding: str) -> str:
    """
    Detect the delimiter used in a text or gzipped file.

    Parameters
    ----------
    file_path : Path
        Path to the input file.

    encoding : str
        File encoding.

    Returns
    -------
    str
        Detected delimiter.
    """

    try:

        if file_path.suffix == ".gz":

            with gzip.open(file_path, "rt", encoding=encoding) as file:
                sample = "".join(islice(file, SAMPLE_LINES))

        else:

            with open(file_path, "r", encoding=encoding) as file:
                sample = "".join(islice(file, SAMPLE_LINES))

        sniffer = csv.Sniffer()

        delimiter = sniffer.sniff(sample).delimiter

        logger.info(f"Delimiter detected: {repr(delimiter)}")

        return delimiter

    except csv.Error:

        logger.warning(
            "Could not automatically detect delimiter. "
            "Falling back to tab delimiter."
        )

        return "\t"

    except Exception as error:

        logger.exception(error)

        raise