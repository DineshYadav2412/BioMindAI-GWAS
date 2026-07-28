"""
Module: pleiotropy.py

Purpose:
Perform the MR-Egger intercept test for horizontal pleiotropy.
"""

from loguru import logger


def test_pleiotropy(
    egger_result: dict,
) -> dict:
    """
    Interpret the MR-Egger intercept test.

    Parameters
    ----------
    egger_result : dict
        Output from run_mr_egger().

    Returns
    -------
    dict
        Pleiotropy report.
    """

    logger.info("Testing for horizontal pleiotropy...")

    intercept = egger_result["intercept"]
    p_value = egger_result["p_value"]

    report = {
        "intercept": intercept,
        "p_value": p_value,
        "pleiotropy": (
            "Present"
            if p_value < 0.05
            else "Not Detected"
        ),
    }

    logger.success("Pleiotropy test completed.")

    return report