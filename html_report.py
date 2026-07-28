"""
Module: html_report.py

Purpose:
Generate an HTML report summarizing the MR analysis.
"""

from pathlib import Path

from loguru import logger


def generate_html_report(
    output_dir: Path,
    ivw: dict,
    egger: dict,
    heterogeneity: dict,
    pleiotropy: dict,
    weighted_median: dict,
    weighted_mode: dict,
) -> Path:
    """
    Generate a simple HTML report.

    Parameters
    ----------
    output_dir : Path
        Output directory.

    Returns
    -------
    Path
        HTML report path.
    """

    logger.info("Generating HTML report...")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    html = f"""
<!DOCTYPE html>

<html>

<head>

<title>BioMind AI MR Report</title>

<style>

body {{

font-family: Arial;

margin:40px;

}}

table {{

border-collapse: collapse;
width:70%;

}}

th, td {{

border:1px solid black;
padding:8px;

}}

th {{

background:#eeeeee;

}}

h1,h2{{

color:#1f4e79;

}}

img{{

width:700px;

}}

</style>

</head>

<body>

<h1>BioMind AI</h1>

<h2>Mendelian Randomization Report</h2>

<hr>

<h2>IVW Result</h2>

<table>

<tr><th>Parameter</th><th>Value</th></tr>

{''.join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k,v in ivw.items())}

</table>

<h2>MR-Egger</h2>

<table>

<tr><th>Parameter</th><th>Value</th></tr>

{''.join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k,v in egger.items())}

</table>

<h2>Heterogeneity</h2>

<table>

<tr><th>Parameter</th><th>Value</th></tr>

{''.join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k,v in heterogeneity.items())}

</table>

<h2>Pleiotropy</h2>

<table>

<tr><th>Parameter</th><th>Value</th></tr>

{''.join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k,v in pleiotropy.items())}

</table>

<h2>Weighted Median</h2>

<table>

<tr><th>Parameter</th><th>Value</th></tr>

{''.join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k,v in weighted_median.items())}

</table>

<h2>Weighted Mode</h2>

<table>

<tr><th>Parameter</th><th>Value</th></tr>

{''.join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k,v in weighted_mode.items())}

</table>

<hr>

<h2>Plots</h2>

<h3>Scatter Plot</h3>

<img src="MR_Scatter_Plot.png">

<h3>Forest Plot</h3>

<img src="Forest_Plot.png">

<h3>Funnel Plot</h3>

<img src="Funnel_Plot.png">

<h3>Leave-One-Out Plot</h3>

<img src="Leave_One_Out_Plot.png">

</body>

</html>
"""

    report = output_dir / "MR_Report.html"

    report.write_text(
        html,
        encoding="utf-8",
    )

    logger.success(
        f"HTML report created: {report}"
    )

    return report