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

# Redirect handler URL to force web browser navigation on mobile devices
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
    index_content = """# 📂 Master Portfolio Asset Directory (Google Drive Index)

This index provides direct reference mapping between portfolio assets, code repositories, and institutional research workbooks stored within the master cloud directory.

---

## ⚡ 4. Quantitative & Trading System Assets

### 4.1 GARCH(1,1) + LSTM FX Implied Volatility Model
* **Asset Class / Field:** Foreign Exchange / Volatility Modeling & Forecasting
* **Core Objective:** Capture ARCH time-varying volatility dynamics alongside deep learning LSTM architectures for short-term implied volatility forecasting.
* **Key Deliverables:** `GARCH_LSTM_Volatility_Forecaster.py`, Monte Carlo simulation notebooks, and backtest results.

---

## 📊 5. Discretionary Macro & Fundamental Equity Pitch Assets

### 5.1 Nasdaq Stock Pitch & Investment Committee Presentation
* **Asset Class / Field:** Equity Capital Markets / Buy-Side Hedge Fund Research
* **Core Objective:** Conclusion-oriented investment pitch deck evaluating valuation sensitivities, competitive moats, and financial projections.
* **Key Deliverables:** Presentation Slide Deck, Dynamic 3-Statement Financial Model Workbooks, and Executive Summary Sheet.
"""
    with open("DRIVE_PORTFOLIO_INDEX.md", "w", encoding="utf-8") as f:
        f.write(index_content)
    print("✅ Successfully generated DRIVE_PORTFOLIO_INDEX.md")

def generate_readme(repo_name, repo_desc):
    """Generates the main README.md by embedding the index and drive link directly."""
    tmpl = get_template(repo_name)
    desc = repo_desc or tmpl["description"]

    # Check if README_template.md exists and use it as base
    if os.path.exists("README_template.md"):
        with open("README_template.md", "r", encoding="utf-8") as f:
            template_content = f.read()
        return template_content

    # Fallback dynamic README generation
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
    
    # 1. Generate local index files
    generate_drive_index()
    
    # 2. Generate updated README
    readme_content = generate_readme(repo_name, None)
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("✅ Successfully updated local README.md")

if __name__ == "__main__":
    sync_repository_assets()
