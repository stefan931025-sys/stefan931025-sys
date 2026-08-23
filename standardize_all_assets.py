import os
import re
import requests

# GitHub Configuration
USERNAME = "stefan931025-sys"
TOKEN = os.getenv("GH_PAT") or os.getenv("GITHUB_TOKEN")
HEADERS = {
    "Authorization": f"token {TOKEN}",
    "Accept": "application/vnd.github.v3+json"
} if TOKEN else {}

# Mobile-safe browser redirect link for Google Drive
PORTFOLIO_DRIVE_URL = "https://www.google.com/url?q=https://drive.google.com/drive/folders/1zN_UiqihbzRAn8ZgxyZ7L94ZBlTszUsq"

def get_template(repo_name):
    """Provides repository metadata and default templates."""
    return {
        "description": "Quantitative & Discretionary Macro Portfolio | Volatility Engines, Systematic Trading & Buy-Side Financial Modeling",
        "topics": [
            "quantitative-finance",
            "trading-systems",
            "macroeconomics",
            "equity-research",
            "financial-modeling",
            "garch"
        ]
    }

def generate_drive_index():
    """Generates the DRIVE_PORTFOLIO_INDEX.md content."""
    index_content = """# 📂 Master Portfolio Asset Directory & Repository Index

This directory maps all production codebases, quantitative trading engines, fundamental research pipelines, and institutional workbooks across the repository ecosystem.

---

## ⚡ 1. Quantitative Volatility & Systematic Trading Engines

* **[hybrid-volatility-forecasting](https://github.com/stefan931025-sys/hybrid-volatility-forecasting)** — GARCH(1,1) + LSTM hybrid model for FX implied volatility forecasting.
* **[Vol-Adjusted-Spread-Trader](https://github.com/stefan931025-sys/Vol-Adjusted-Spread-Trader)** — Dynamic volatility-adjusted spread execution engine.
* **[Multi-Leg-Statistical-Arbitrage-Terminal](https://github.com/stefan931025-sys/Multi-Leg-Statistical-Arbitrage-Terminal)** — Multi-asset stat-arb execution & cointegration terminal.
* **[Discretionary-Pairs-Execution-Desk](https://github.com/stefan931025-sys/Discretionary-Pairs-Execution-Desk)** — Discretionary relative value execution desk & pair analytics.
* **[relative-value-pairs-tool](https://github.com/stefan931025-sys/relative-value-pairs-tool)** — Quantitative mean-reversion & spread analytics engine.
* **[Fundamental-Pairs-Trading](https://github.com/tshepokotelo95-commits/Fundamental-Pairs-Trading)** — Fundamental & statistical pair trading execution engine.
* **[Quantitative-Market-Analysis](https://github.com/tshepokotelo95-commits/Quantitative-Market-Analysis)** — Quantitative cross-asset market analytics & time-series research.
* **[order-book-microstructure-engine](https://github.com/stefan931025-sys/order-book-microstructure-engine)** — Limit Order Book (LOB) mechanics, OFI & execution slippage model.
* **[cross-asset-momentum-carry](https://github.com/stefan931025-sys/cross-asset-momentum-carry)** — Multi-factor cross-asset momentum & carry alpha engine with volatility scaling.

---

## 🎯 2. Discretionary Trading & Macro Overlay Engines

* **[discretionary-fx-vol-catalyst-desk](https://github.com/stefan931025-sys/discretionary-fx-vol-catalyst-desk)** — Discretionary macro vol overlay integrating GARCH/LSTM IV predictions with central bank catalyst windows.
* **[macro-rv-discretionary-terminal](https://github.com/stefan931025-sys/macro-rv-discretionary-terminal)** — Discretionary relative value desk evaluating quantitative stat-arb Z-scores against macro/earnings risk.

---

## 📐 3. Portfolio Optimization & Risk Systems

* **[portfolio-optimization-suite](https://github.com/stefan931025-sys/portfolio-optimization-suite)** — Institutional portfolio construction, risk-parity, and mean-variance optimization framework.
* **[Portfolio-Research-](https://github.com/tshepokotelo95-commits/Portfolio-Research-)** — Systematic asset allocation and risk factor research repository.

---

## 📊 4. Fundamental Equity Research & Valuation Pipelines

* **[buy-side-dcf-lbo-engine](https://github.com/stefan931025-sys/buy-side-dcf-lbo-engine)** — Institutional 3-statement DCF valuation engine and LBO sensitivity suite for buy-side research.
* **[openai-valuation-report](https://github.com/stefan931025-sys/openai-valuation-report)** — AI-powered equity research report generator and fundamental analyst assistant.
* **[DCF-Valuation-Model-Pipeline-](https://github.com/stefan931025-sys/DCF-Valuation-Model-Pipeline-)** — Dynamic automated Discounted Cash Flow (DCF) modeling pipeline.
* **[DCF-Valuation-Model](https://github.com/tshepokotelo95-commits/DCF-Valuation-Model)** — Institutional 3-statement DCF valuation workbook engine.
* **[discretionary-valuation-engine](https://github.com/stefan931025-sys/discretionary-valuation-engine)** — 3-Statement valuation & scenario sensitivity suite.
* **[discretionary-vol-dashboard](https://github.com/stefan931025-sys/discretionary-vol-dashboard)** — Macro volatility surface & cross-asset execution dashboard.

---

## 🛠️ 5. Operational & Infrastructure Automation

* **[discretionary-outreach-tracker](https://github.com/stefan931025-sys/discretionary-outreach-tracker)** — Recruiter & institutional talent matching automation suite.
* **[Legal-automation-suite](https://github.com/stefan931025-sys/Legal-automation-suite)** / **[Legal-automation-suite-2](https://github.com/stefan931025-sys/Legal-automation-suite-2)** — Legal documentation & compliance automation tools.
"""
    with open("DRIVE_PORTFOLIO_INDEX.md", "w", encoding="utf-8") as f:
        f.write(index_content)
    print("✅ Successfully generated DRIVE_PORTFOLIO_INDEX.md")

def generate_readme(repo_name, repo_desc):
    """Generates the main README.md by embedding the index and drive link directly."""
    if os.path.exists("README_template.md"):
        with open("README_template.md", "r", encoding="utf-8") as f:
            template_content = f.read()
        return template_content

    drive_index_content = ""
    if os.path.exists("DRIVE_PORTFOLIO_INDEX.md"):
        with open("DRIVE_PORTFOLIO_INDEX.md", "r", encoding="utf-8") as f:
            drive_index_content = f.read()

    return f"""# Tshepo Stefan Kotelo | Quantitative & Discretionary Macro Portfolio

[![Autonomous Portfolio Sync](https://github.com/{USERNAME}/{repo_name}/actions/workflows/auto_update_portfolio.yml/badge.svg)](https://github.com/{USERNAME}/{repo_name}/actions)
![Python Version](https://img.shields.io/badge/Python-3.10-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**Buy-Side Trading & Financial Analytics** | CFA Level 1 Candidate • FMVA Candidate  
*Specializing in quantitative volatility forecasting, automated macro execution engines, and fundamental equity research.*

---

## Executive Summary & Technical Architecture

This portfolio showcases an end-to-end suite of quantitative trading systems, discretionary macro execution tools, and institutional equity research. The work bridges **data science (Python, GARCH, LSTM, PyTorch)** with **discretionary macro trading** and **buy-side financial modeling**.

---

## 🎓 Higher Education & Professional Candidateships

* **Bachelor of Business Administration (BBA)** — *University of South Africa (UNISA)* (Specialization: Business Management)
* **Higher National Diploma (HND) in Business** — *Bloomsbury Institute London* (formerly London School of Business & Management)
* **CFA Level 1 Candidate** — *CFA Institute*
* **FMVA Candidate** — *Corporate Finance Institute (CFI)*

---

## 📜 Verified Institutional Credentials & Leadership Certifications

* **McKinsey & Company** — *McKinsey Forward Program Graduate* (July 2025) `[Verified]`
* **Dominion Financial Review Ltd** — *Dominion Programme: Finance Research Assessment* (July 2025) `[Verified]`
* **Goldman Sachs** — *Financial & Quantitative Analysis Simulation* `[Verified]`
* **Goldman Sachs** — *Operations Job Simulation* `[Verified]`
* **Goldman Sachs** — *Risk Management Track Simulation* `[Verified]`
* **J.P. Morgan** — *Investment Banking Job Simulation* `[Verified]`
* **Bank of America** — *Investment Banking Job Simulation* `[Verified]`
* **Citi** — *Markets Sales & Trading Job Simulation* `[Verified]`
* **Citi** — *Investment Banking Job Simulation* `[Verified]`
* **Fidelity International** — *Investment Management Job Simulation* `[Verified]`
* **Standard Chartered** — *Credit Analyst Job Simulation* `[Verified]`

---

{drive_index_content}

---

## 📂 Direct Cloud Storage Directory (Google Drive)

To review raw Excel workbooks, PDF decks, and full financial research files directly:

👉 **[Open Master Google Drive Portfolio Folder]({PORTFOLIO_DRIVE_URL})**
"""

def sync_repository_assets():
    """Builds index files and syncs README.md."""
    repo_name = "stefan931025-sys"
    
    generate_drive_index()
    readme_content = generate_readme(repo_name, None)
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("✅ Successfully updated local README.md")

if __name__ == "__main__":
    sync_repository_assets()
