"""
Module: encoding_detector.py

Purpose:
Detect the character encoding of GWAS summary statistics files.
"""

from pathlib import Path
import gzip

import chardet
from loguru import logger


def detect_encoding(file_path: Path) -> str:
    """
    Detect the encoding of a text or gzipped file.

    Parameters
    ----------
    file_path : Path
        Path to the input file.

    Returns
    -------
    str
        Detected encoding.
    """

    try:

        if file_path.suffix == ".gz":

            with gzip.open(file_path, "rb") as file:
                raw_data = file.read(100000)

        else:

            with open(file_path, "rb") as file:
                raw_data = file.read(100000)

        result = chardet.detect(raw_data)

        encoding = result["encoding"]

        confidence = result["confidence"]

        logger.info(
            f"Encoding detected: {encoding} "
            f"(confidence={confidence:.2f})"
        )

        return encoding

    except Exception as error:

        logger.exception(error)

        raise
    
    