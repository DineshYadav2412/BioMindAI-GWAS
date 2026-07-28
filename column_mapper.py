"""
Module: column_mapper.py

Purpose:
Map GWAS column names from different sources to
BioMind AI's standard column names.
"""

from loguru import logger
import polars as pl


COLUMN_MAPPING = {

    "SNP": [
        "SNP",
        "rsid",
        "rsID",
        "variant_id",
        "MarkerName",
    ],

    "CHR": [
        "CHR",
        "chromosome",
        "chrom",
        "chr",
    ],

    "POS": [
        "BP",
        "POS",
        "position",
        "base_pair_location",
        "pos",
    ],

    "EA": [
        "EA",
        "A1",
        "effect_allele",
        "ALT",
        "alt",
    ],

    "OA": [
        "OA",
        "A2",
        "other_allele",
        "REF",
        "ref",
    ],

    "BETA": [
        "BETA",
        "beta",
        "Effect",
        "effect",
    ],

    "SE": [
        "SE",
        "se",
        "StdErr",
        "stderr",
    ],

    "P": [
        "P",
        "p",
        "PVAL",
        "pval",
        "p_value",
    ],

    "EAF": [
        "EAF",
        "eaf",
        "AF",
        "freq",
        "effect_allele_frequency",
    ],
}

def map_columns(df: pl.DataFrame) -> pl.DataFrame:
    """
    Rename GWAS columns to BioMind AI's
    standard column names.
    """

    try:

        rename_dict = {}

        for standard_name, possible_names in COLUMN_MAPPING.items():

            for column in possible_names:

                if column in df.columns:

                    rename_dict[column] = standard_name

                    break

        df = df.rename(rename_dict)

        logger.info("Mapped columns:")

        for original, new in rename_dict.items():
            logger.info(f"  {original} -> {new}")

        required_columns = [
            "SNP",
            "BETA",
            "SE",
            "P",
        ]

        missing_columns = [
            column
            for column in required_columns
            if column not in df.columns
        ]

        if missing_columns:
            logger.warning(
                f"Missing required columns: {missing_columns}"
            )

        return df

    except Exception as error:

        logger.exception(error)

        raise