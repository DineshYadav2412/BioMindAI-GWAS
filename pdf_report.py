"""
Module: pdf_report.py

Purpose:
Generate a PDF report for Mendelian Randomization results.
"""

from pathlib import Path

from loguru import logger

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)


def add_dictionary(title, dictionary, story, styles):
    """
    Add a dictionary section to the PDF.
    """

    story.append(
        Paragraph(f"<b>{title}</b>", styles["Heading2"])
    )

    story.append(Spacer(1, 10))

    for key, value in dictionary.items():
        story.append(
            Paragraph(
                f"{key}: {value}",
                styles["BodyText"],
            )
        )

    story.append(Spacer(1, 20))


def generate_pdf_report(
    output_dir: Path,
    ivw: dict,
    egger: dict,
    heterogeneity: dict,
    pleiotropy: dict,
    weighted_median: dict,
    weighted_mode: dict,
) -> Path:
    """
    Generate a PDF MR report.
    """

    logger.info("Generating PDF report...")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    pdf_file = output_dir / "MR_Report.pdf"

    document = SimpleDocTemplate(
        str(pdf_file)
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "BioMind AI",
            styles["Title"],
        )
    )

    story.append(
        Paragraph(
            "Mendelian Randomization Report",
            styles["Heading1"],
        )
    )

    story.append(Spacer(1, 20))

    add_dictionary(
        "IVW Result",
        ivw,
        story,
        styles,
    )

    add_dictionary(
        "MR-Egger",
        egger,
        story,
        styles,
    )

    add_dictionary(
        "Heterogeneity",
        heterogeneity,
        story,
        styles,
    )

    add_dictionary(
        "Pleiotropy",
        pleiotropy,
        story,
        styles,
    )

    add_dictionary(
        "Weighted Median",
        weighted_median,
        story,
        styles,
    )

    add_dictionary(
        "Weighted Mode",
        weighted_mode,
        story,
        styles,
    )

    document.build(story)

    logger.success(
        f"PDF report saved to {pdf_file}"
    )

    return pdf_file