"""
Main MR analysis pipeline for BioMind AI.
"""

from pathlib import Path

from loguru import logger

from tools.harmonizer import (
    load_dataset,
    harmonize,
)

from tools.instrument_selector import (
    select_instruments,
)

from tools.f_statistics import (
    calculate_f_statistics,
)

from tools.mr_ivw import run_ivw
from tools.mr_egger import run_mr_egger

from tools.heterogeneity import (
    calculate_heterogeneity,
)

from tools.pleiotropy import (
    test_pleiotropy,
)

from tools.weighted_median import (
    run_weighted_median,
)

from tools.weighted_mode import (
    run_weighted_mode,
)

from tools.leave_one_out import (
    run_leave_one_out,
)

from tools.single_snp import (
    run_single_snp,
)


from tools.scatter_plot import (
    create_scatter_plot,
)

from tools.forest_plot import (
    create_forest_plot,
)

from tools.funnel_plot import (
    create_funnel_plot,
)


from tools.leave_one_out_plot import (
    create_leave_one_out_plot,
)


from tools.result_exporter import (
    export_results,
)

from tools.excel_exporter import (
    export_excel,
)

from tools.html_report import (
    generate_html_report,
)

from tools.pdf_report import (
    generate_pdf_report,
)





def run_pipeline(
    exposure_file: Path,
    outcome_file: Path,
    progress_callback=None,
):
    """Run Mendelian Randomization pipeline."""
    """Run Mendelian Randomization pipeline."""

    

    if not exposure_file.exists():
        print("\n❌ Exposure file not found.")
        return

    if not outcome_file.exists():
        print("\n❌ Outcome file not found.")
        return

    try:
        
        
        
        logger.info("Loading exposure dataset...")

        if progress_callback:
            progress_callback(
        10,
        "Loading exposure dataset...",
        )

        exposure = load_dataset(
        exposure_file,
        )

        logger.info("Loading outcome dataset...")

        if progress_callback:
            progress_callback(
        20,
        "Loading outcome dataset...",
        )

        outcome = load_dataset(
        outcome_file,
        )

        # =====================================================
        # STEP 1 : Load Datasets
        # =====================================================

        logger.info("Loading exposure")

        if progress_callback:
            progress_callback(
            10,
        "Loading exposure dataset...",
        )

        # =====================================================
        # STEP 2 : Harmonization
        # =====================================================

        logger.info("Harmonizing datasets...")
        harmonized, harmonization_report = harmonize(
            exposure,
            outcome,
        )

        # =====================================================
        # STEP 3 : Instrument Selection
        # =====================================================

        logger.info("Selecting instruments...")
        instruments, instrument_report = select_instruments(
            harmonized,
        )

        # =====================================================
        # STEP 4 : F Statistics
        # =====================================================

        logger.info("Calculating F statistics...")
        strong_instruments, f_report = calculate_f_statistics(
            instruments,
        )

        # =====================================================
        # STEP 5 : IVW
        # =====================================================

        logger.info("Running IVW...")
        ivw_result = run_ivw(
            strong_instruments,
        )

        # =====================================================
        # STEP 6 : Heterogeneity
        # =====================================================

        logger.info("Calculating heterogeneity...")
        heterogeneity_report = calculate_heterogeneity(
            strong_instruments,
            ivw_result["beta"],
        )

        # =====================================================
        # STEP 7 : MR-Egger
        # =====================================================

        logger.info("Running MR-Egger...")
        egger_result = run_mr_egger(
            strong_instruments,
        )

        # =====================================================
        # STEP 8 : Pleiotropy
        # =====================================================

        logger.info("Testing horizontal pleiotropy...")
        pleiotropy_report = test_pleiotropy(
            egger_result,
        )

        # =====================================================
        # STEP 9 : Weighted Median
        # =====================================================

        logger.info("Running Weighted Median...")
        weighted_median_result = run_weighted_median(
            strong_instruments,
        )

        # =====================================================
        # STEP 10 : Weighted Mode
        # =====================================================

        logger.info("Running Weighted Mode...")
        weighted_mode_result = run_weighted_mode(
            strong_instruments,
        )

        # =====================================================
        # STEP 11 : Leave-One-Out
        # =====================================================

        logger.info("Running Leave-One-Out...")
        leave_one_out_result = run_leave_one_out(
            strong_instruments,
        )
        
        # =====================================================
        # STEP 11 : Leave-One-Out
        # =====================================================

        logger.info("Running Leave-One-Out...")
        leave_one_out_result = run_leave_one_out(
        strong_instruments,
        )
        
        # =====================================================
        # STEP 12 : Single SNP Analysis
        # =====================================================

        logger.info("Running Single SNP analysis...")
        single_snp_result = run_single_snp(
        strong_instruments,
        )
        
        # =====================================================
        # STEP 13 : Scatter Plot
        # =====================================================

        logger.info("Creating scatter plot...")

        scatter_plot = create_scatter_plot(
        strong_instruments,
        ivw_result["beta"],
        )
        
        
        # =====================================================
        # STEP 14 : Forest Plot
        # =====================================================

        logger.info("Creating forest plot...")

        forest_plot = create_forest_plot(
        single_snp_result,
        ivw_result["beta"],
        )
        
        # =====================================================
        # STEP 15 : Funnel Plot
        # =====================================================

        logger.info("Creating Funnel Plot...")

        funnel_plot = create_funnel_plot(
        single_snp_result,
        )
        
        
        # =====================================================
        # STEP 16 : Leave-One-Out Plot
        # =====================================================

        logger.info("Creating Leave-One-Out Plot...")

        leave_one_out_plot = create_leave_one_out_plot(
        leave_one_out_result,
        )
        
        # =====================================================
        # STEP 17 : Export Results
        # =====================================================

        logger.info("Exporting results...")

        export_results(
        output_dir=Path("reports"),
        harmonized=harmonized,
        strong_instruments=strong_instruments,
        single_snp=single_snp_result,
        leave_one_out=leave_one_out_result,
        ivw=ivw_result,
        egger=egger_result,
        heterogeneity=heterogeneity_report,
        pleiotropy=pleiotropy_report,
        weighted_median=weighted_median_result,
        weighted_mode=weighted_mode_result,
        )
        
        
        # =====================================================
        # STEP 18 : Excel Export
        # =====================================================

        logger.info("Exporting Excel workbook...")

        excel_file = export_excel(
        output_dir=Path("reports"),
        harmonized=harmonized,
        strong_instruments=strong_instruments,
        single_snp=single_snp_result,
        leave_one_out=leave_one_out_result,
        ivw=ivw_result,
        egger=egger_result,
        heterogeneity=heterogeneity_report,
        pleiotropy=pleiotropy_report,
        weighted_median=weighted_median_result,
        weighted_mode=weighted_mode_result,
        )
        
        # =====================================================
        # STEP 19 : HTML REPORT
        # =====================================================

        logger.info("Generating HTML report...")

        html_report = generate_html_report(
        output_dir=Path("reports"),
        ivw=ivw_result,
        egger=egger_result,
        heterogeneity=heterogeneity_report,
        pleiotropy=pleiotropy_report,
        weighted_median=weighted_median_result,
        weighted_mode=weighted_mode_result,
        )
        
        
        
        # =====================================================
        # STEP 20 : PDF REPORT
        # =====================================================

        logger.info("Generating PDF report...")

        pdf_report = generate_pdf_report(
        output_dir=Path("reports"),
        ivw=ivw_result,
        egger=egger_result,
        heterogeneity=heterogeneity_report,
        pleiotropy=pleiotropy_report,
        weighted_median=weighted_median_result,
        weighted_mode=weighted_mode_result,
        )
        
        
        # =====================================================
        # DISPLAY RESULTS
        # =====================================================

        print("\n" + "=" * 60)
        print("HARMONIZATION")
        print("=" * 60)

        for key, value in harmonization_report.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("INSTRUMENT SELECTION")
        print("=" * 60)

        for key, value in instrument_report.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("F STATISTICS")
        print("=" * 60)

        for key, value in f_report.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("IVW RESULT")
        print("=" * 60)

        for key, value in ivw_result.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("HETEROGENEITY")
        print("=" * 60)

        for key, value in heterogeneity_report.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("MR-EGGER RESULT")
        print("=" * 60)

        for key, value in egger_result.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("PLEIOTROPY TEST")
        print("=" * 60)

        for key, value in pleiotropy_report.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("WEIGHTED MEDIAN")
        print("=" * 60)

        for key, value in weighted_median_result.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("WEIGHTED MODE")
        print("=" * 60)

        for key, value in weighted_mode_result.items():
            print(f"{key:<30}: {value}")

        print("\n" + "=" * 60)
        print("LEAVE-ONE-OUT ANALYSIS")
        print("=" * 60)

        print(leave_one_out_result)

        print("\n" + "=" * 60)
        print("PIPELINE COMPLETED")
        print("=" * 60)
        print("✅ Mendelian Randomization completed successfully.")


        print("\n" + "=" * 60)
        print("SINGLE SNP ANALYSIS")
        print("=" * 60)

        print(single_snp_result)
        
        print("\n" + "=" * 60)
        print("SCATTER PLOT")
        print("=" * 60)
        print(f"Saved to: {scatter_plot}")
        
        
        print("\n" + "=" * 60)
        print("FOREST PLOT")
        print("=" * 60)
        print(f"Saved to: {forest_plot}")
        
        print("\n" + "=" * 60)
        print("FUNNEL PLOT")
        print("=" * 60)

        print(f"Saved to: {funnel_plot}")
        
        print("\n" + "=" * 60)
        print("LEAVE-ONE-OUT PLOT")
        print("=" * 60)

        print(f"Saved to: {leave_one_out_plot}")
        
        print("\n" + "=" * 60)
        print("RESULT EXPORT")
        print("=" * 60)

        print("Results saved in:")
        print("reports/")
        
        
        print("\n" + "=" * 60)
        print("EXCEL EXPORT")
        print("=" * 60)
        print(f"Workbook saved to: {excel_file}")
        
        
        print("\n" + "=" * 60)
        print("HTML REPORT")
        print("=" * 60)
        print(f"Saved to: {html_report}")
        
        
        print("\n" + "=" * 60)
        print("PDF REPORT")
        print("=" * 60)
        print(f"Saved to: {pdf_report}")
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
    except Exception as error:
        logger.exception(error)
        print("\n❌ MR pipeline failed. Please check the log for details.")


if __name__ == "__main__":
    main()