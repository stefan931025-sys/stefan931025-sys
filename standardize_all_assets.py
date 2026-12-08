import os

USERNAME = "stefan931025-sys"
PORTFOLIO_DRIVE_URL = os.getenv(
    "PORTFOLIO_DRIVE_URL",
    "https://drive.google.com/drive/folders/1SZH3tIW6aDTqwsx7QEhWSjD546H7q5TD",
)


def generate_drive_index() -> str:
    """Builds DRIVE_PORTFOLIO_INDEX.md with curated trading, risk, and valuation repositories."""
    index_content = f"""## 1. Quantitative Volatility & Systematic Trading Engines

* [hybrid-volatility-forecasting](https://github.com/{USERNAME}/hybrid-volatility-forecasting) — GARCH(1,1) + LSTM hybrid model for FX implied volatility forecasting.
* [Vol-Adjusted-Spread-Trader](https://github.com/{USERNAME}/Vol-Adjusted-Spread-Trader) — Dynamic volatility-adjusted spread execution engine.
* [Multi-Leg-Statistical-Arbitrage-Terminal](https://github.com/{USERNAME}/Multi-Leg-Statistical-Arbitrage-Terminal) — Multi-asset stat-arb execution & cointegration terminal.
* [Discretionary-Pairs-Execution-Desk](https://github.com/{USERNAME}/Discretionary-Pairs-Execution-Desk) — Discretionary relative value execution desk & pair analytics.
* [relative-value-pairs-tool](https://github.com/{USERNAME}/relative-value-pairs-tool) — Quantitative mean-reversion & spread analytics engine.
* [Fundamental-Pairs-Trading](https://github.com/{USERNAME}/Fundamental-Pairs-Trading) — Fundamental & statistical pair trading execution engine.
* [Quantitative-Market-Analysis](https://github.com/{USERNAME}/Quantitative-Market-Analysis) — Quantitative cross-asset market analytics & time-series research.
* [order-book-microstructure-engine](https://github.com/{USERNAME}/order-book-microstructure-engine) — Limit Order Book (LOB) mechanics, OFI & execution slippage model.
* [cross-asset-momentum-carry](https://github.com/{USERNAME}/cross-asset-momentum-carry) — Multi-factor cross-asset momentum & carry alpha engine with volatility scaling.
* [institutional-execution-gateway](https://github.com/{USERNAME}/institutional-execution-gateway) — Institutional order routing, execution controls, and market access framework.
* [Multi-Asset-Portfolio-VaR-Stress-Testing-Suite](https://github.com/{USERNAME}/Multi-Asset-Portfolio-VaR-Stress-Testing-Suite) — Multi-asset Value-at-Risk (VaR) and macro stress-testing framework.
* [discretionary-vol-dashboard](https://github.com/{USERNAME}/discretionary-vol-dashboard) — Macro volatility surface & cross-asset execution dashboard.

## 2. Discretionary Trading & Macro Overlay Engines

* [discretionary-fx-vol-catalyst-desk](https://github.com/{USERNAME}/discretionary-fx-vol-catalyst-desk) — Discretionary macro vol overlay integrating GARCH/LSTM IV predictions with central bank catalyst windows.
* [macro-rv-discretionary-terminal](https://github.com/{USERNAME}/macro-rv-discretionary-terminal) — Discretionary relative value desk evaluating quantitative stat-arb Z-scores against macro/earnings risk.

## 3. Portfolio & Risk Systems

* [Portfolio-Research](https://github.com/{USERNAME}/Portfolio-Research) — Systematic asset allocation and risk factor research repository.

## 4. Fundamental Equity Research & Valuation Pipelines

* [Dynamic-M-A-Accretion-Dilution-LBO-Model](https://github.com/{USERNAME}/Dynamic-M-A-Accretion-Dilution-LBO-Model) — Buy-side M&A accretion/dilution and LBO capital structure modeling engine.
* [buy-side-dcf-lbo-engine](https://github.com/{USERNAME}/buy-side-dcf-lbo-engine) — Institutional 3-statement DCF valuation engine and LBO sensitivity suite for buy-side research.
* [13-Week-Cash-Flow-Direct-Indirect-Forecasting-Engine](https://github.com/{USERNAME}/13-Week-Cash-Flow-Direct-Indirect-Forecasting-Engine) — 13-week liquidity and cash flow forecasting engine using direct and indirect methods.
* [DCF-Valuation-Model-Pipeline](https://github.com/{USERNAME}/DCF-Valuation-Model-Pipeline) — Dynamic automated Discounted Cash Flow (DCF) modeling pipeline.
* [DCF-Valuation-Model](https://github.com/{USERNAME}/DCF-Valuation-Model) — Institutional 3-statement DCF valuation workbook engine.
* [discretionary-valuation-engine](https://github.com/{USERNAME}/discretionary-valuation-engine) — 3-statement valuation & scenario sensitivity suite.
"""

    with open("DRIVE_PORTFOLIO_INDEX.md", "w", encoding="utf-8") as f:
        f.write(index_content)

    print("Successfully generated DRIVE_PORTFOLIO_INDEX.md")
    return index_content


def generate_readme(repo_name: str, drive_index_content: str) -> str:
    """Generates the main profile README.md by embedding the repository index."""
    if os.path.exists("README_template.md"):
        with open("README_template.md", "r", encoding="utf-8") as f:
            template = f.read()
        if "{{DRIVE_PORTFOLIO_INDEX}}" in template:
            return template.replace("{{DRIVE_PORTFOLIO_INDEX}}", drive_index_content)

    return f"""# Tshepo Stefan Kotelo | Quantitative & Discretionary Macro Portfolio

[![Autonomous Portfolio Sync](https://github.com/{USERNAME}/{repo_name}/actions/workflows/auto_update_portfolio.yml/badge.svg)](https://github.com/{USERNAME}/{repo_name}/actions)
[![Python Version](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Buy-Side Trading & Financial Analytics | CFA Level I Candidate | FMVA Candidate**
*Specializing in fundamental and quantitative market research, volatility and risk discipline, and buy-side valuation modeling.*

---

## Executive Summary & Technical Architecture

This portfolio showcases trading, risk/stress-testing, and buy-side fundamental valuation work across equities, FX, and capital structure modeling in Python, SQL, and Excel.

---

## Higher Education & Credentials

* **Bachelor of Business Administration (BBA) — Business Management** — *University of South Africa (UNISA)*
* **Higher National Diploma (HND) — Business Administration** — *Bloomsbury Institute London (formerly London School of Business & Management)*
* **CFA Level I Candidate** — *CFA Institute*
* **FMVA Candidate** — *Corporate Finance Institute (CFI)*
* **McKinsey Forward Program** — *Completed July 2025*

---

## Virtual Experience Programs

* **Goldman Sachs** — *Risk Virtual Experience; Operations Virtual Experience*
* **Citi** — *Investment Banking Virtual Experience; Markets Sales & Trading Virtual Experience*
* **Fidelity International** — *Investment Management Virtual Experience*
* **Standard Chartered** — *Credit Analyst Virtual Experience*

---

{drive_index_content}
---

## Direct Cloud Storage Directory (Google Drive)

To review research decks, valuation models, and portfolio documentation:

**[Open Research & Trading Portfolio Folder]({PORTFOLIO_DRIVE_URL})**
"""


def sync_repository_assets() -> None:
    """Builds index files and syncs README.md."""
    repo_name = USERNAME
    drive_index_content = generate_drive_index()
    readme_content = generate_readme(repo_name, drive_index_content)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("Successfully updated local README.md")


if __name__ == "__main__":
    sync_repository_assets()
