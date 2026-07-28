"""
Main entry point for BioMind AI.

Purpose:
Run the complete GWAS preprocessing pipeline.
"""

from pathlib import Path

from loguru import logger

from config import (
    PROJECT_NAME,
    VERSION,
    REPORT_FOLDER,
    CLEAN_FILE_SUFFIX,
)

from tools.file_reader import read_gwas_file
from tools.column_mapper import map_columns
from tools.qc_checker import run_qc
from tools.validator import validate_gwas
from tools.cleaner import clean_gwas, save_cleaned_file
from tools.allele_checker import check_alleles
from tools.report_generator import (
    save_json_report,
    save_summary,
)


def main() -> None:
    """Run the BioMind AI preprocessing pipeline."""

    print("=" * 60)
    print(f"{PROJECT_NAME:^60}")
    print(f"Version {VERSION}".center(60))
    print("GWAS Preprocessing Pipeline".center(60))
    print("=" * 60)

    # ---------------------------------------------------------
    # Get GWAS file
    # ---------------------------------------------------------

    file_name = input(
        "\nEnter the full path of your GWAS file:\n> "
    ).strip()

    file_path = Path(file_name)

    if not file_path.exists():
        print(f"\n❌ File not found:\n{file_path}")
        return

    try:

        # =====================================================
        # STEP 1 : Read GWAS File
        # =====================================================

        logger.info("Reading GWAS file...")
        df = read_gwas_file(file_path)

        # =====================================================
        # STEP 2 : Column Mapping
        # =====================================================

        logger.info("Mapping columns...")
        df = map_columns(df)

        # =====================================================
        # STEP 3 : QC
        # =====================================================

        logger.info("Running quality control...")
        qc_report = run_qc(df)

        # =====================================================
        # STEP 4 : Validation
        # =====================================================

        logger.info("Running biological validation...")
        validation_report = validate_gwas(df)

        # =====================================================
        # STEP 5 : Allele Check
        # =====================================================

        logger.info("Checking alleles...")
        allele_report = check_alleles(df)

        # =====================================================
        # STEP 6 : Cleaning
        # =====================================================

        logger.info("Cleaning GWAS data...")
        clean_df, cleaning_report = clean_gwas(df)

        # =====================================================
        # STEP 7 : Save Cleaned Dataset
        # =====================================================

        output_file = file_path.with_name(
            file_path.stem + CLEAN_FILE_SUFFIX
        )

        save_cleaned_file(clean_df, output_file)

        # =====================================================
        # STEP 8 : Generate Reports
        # =====================================================

        reports_dir = file_path.parent / REPORT_FOLDER

        save_json_report(
            qc_report,
            reports_dir / "QC_Report.json",
        )

        save_json_report(
            validation_report,
            reports_dir / "Validation_Report.json",
        )

        save_json_report(
            allele_report,
            reports_dir / "Allele_Report.json",
        )

        save_json_report(
            cleaning_report,
            reports_dir / "Cleaning_Report.json",
        )

        save_summary(
            qc_report,
            validation_report,
            cleaning_report,
            reports_dir / "Pipeline_Summary.txt",
        )

        # =====================================================
        # QC SUMMARY
        # =====================================================

        print("\n" + "=" * 60)
        print("QC SUMMARY")
        print("=" * 60)

        print(f"Rows               : {qc_report['rows']:,}")
        print(f"Columns            : {qc_report['columns']}")
        print(f"Duplicate Rows     : {qc_report['duplicate_rows']}")
        print(f"Invalid P-values   : {qc_report['invalid_p_values']}")
        print(f"QC Status          : {qc_report['status']}")

        print("\nMissing Values")
        print("-" * 60)

        for column, count in qc_report["missing_values"].items():
            print(f"{column:<20}: {count}")

        # =====================================================
        # VALIDATION SUMMARY
        # =====================================================

        print("\n" + "=" * 60)
        print("VALIDATION SUMMARY")
        print("=" * 60)

        print(f"Missing Columns : {validation_report['missing_columns']}")
        print(f"Duplicate SNPs  : {validation_report['duplicate_snps']}")
        print(f"Invalid P       : {validation_report['invalid_p_values']}")
        print(f"Invalid SE      : {validation_report['invalid_se']}")
        print(f"Invalid Beta    : {validation_report['invalid_beta']}")
        print(f"Invalid Chr     : {validation_report['invalid_chromosomes']}")
        print(f"Invalid Pos     : {validation_report['invalid_positions']}")

        # =====================================================
        # ALLELE SUMMARY
        # =====================================================

        print("\n" + "=" * 60)
        print("ALLELE SUMMARY")
        print("=" * 60)

        for key, value in allele_report.items():
            print(f"{key:<30}: {value}")

        # =====================================================
        # CLEANING SUMMARY
        # =====================================================

        print("\n" + "=" * 60)
        print("CLEANING SUMMARY")
        print("=" * 60)

        for key, value in cleaning_report.items():
            print(f"{key:<30}: {value}")

        # =====================================================
        # OUTPUT
        # =====================================================

        print("\n" + "=" * 60)
        print("OUTPUT FILES")
        print("=" * 60)

        print(f"Cleaned GWAS File : {output_file}")
        print(f"Reports Folder    : {reports_dir}")

        print("\n✅ Pipeline completed successfully.")

    except Exception as error:
        logger.exception(error)
        print("\n❌ Pipeline failed. Check the log above for details.")


if __name__ == "__main__":
    main()