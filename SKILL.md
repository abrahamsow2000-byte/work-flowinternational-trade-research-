---
name: "research-paper-iet"
description: "Guides undergraduate International Economics and Trade students through complete research paper development with GitHub integration. Invoke when writing research papers, doing literature reviews, or needing guidance on trade economics methodology."
---

# International Economics and Trade Research Paper Skill

A comprehensive, step-by-step guide for undergraduate students writing research papers in International Economics and Trade, integrated with GitHub workflows for version control and collaborative research management.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Topic Selection Methodology](#topic-selection)
3. [Literature Review Framework](#literature-review)
4. [Research Methodology](#methodology)
5. [Data Collection Protocols](#data-collection)
6. [Data Analysis Techniques](#data-analysis)
7. [Theoretical Framework Application](#theory)
8. [Academic Writing Conventions](#writing)
9. [GitHub Integration](#github)
10. [Citation Management](#citations)
11. [Progress Tracking](#progress)
12. [Example Papers](#examples)

---

<a name="getting-started"></a>
## 1. Getting Started

### Research Paper Development Lifecycle

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    RESEARCH PAPER DEVELOPMENT LIFECYCLE                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────┐    ┌──────────────┐    ┌─────────────┐    ┌──────────────┐   │
│  │  Topic   │───▶│  Literature  │───▶│ Methodology │───▶│    Data      │   │
│  │ Selection│    │    Review    │    │  Selection  │    │  Collection  │   │
│  └──────────┘    └──────────────┘    └─────────────┘    └──────────────┘   │
│                                                                    │         │
│                                                                    ▼         │
│  ┌──────────┐    ┌──────────────┐    ┌─────────────┐    ┌──────────────┐   │
│  │ Conclusion│◀──│  Discussion  │◀──│   Results   │◀───│    Data      │   │
│  │  & Final  │    │  & Implications│  │  Analysis  │    │   Analysis   │   │
│  │  Review   │    │              │    │             │    │              │   │
│  └──────────┘    └──────────────┘    └─────────────┘    └──────────────┘   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Recommended Repository Structure

```
your-research-paper/
├── README.md                          # Project overview and abstract
├── LICENSE                            # Academic integrity statement
│
├── 01-topic-selection/
│   ├── topic_proposal.md              # Initial topic proposal
│   ├── topic_evaluation.md             # Evaluation criteria analysis
│   └── supervisor_feedback.md         # Feedback from supervisor
│
├── 02-literature-review/
│   ├── search_strategy.md             # Database search documentation
│   ├── sources/
│   │   ├── primary_sources/           # Core academic papers
│   │   ├── secondary_sources/         # Review articles, textbooks
│   │   └── data_sources/              # Data documentation
│   ├── literature_matrix.md           # Source evaluation matrix
│   └── synthesis_notes.md             # Thematic synthesis notes
│
├── 03-methodology/
│   ├── methodology_choice.md          # Justification of approach
│   ├── qualitative_methods.md         # If applicable
│   ├── quantitative_methods.md        # If applicable
│   └── data_sources.md                # Data source documentation
│
├── 04-data/
│   ├── raw/                           # Original downloaded data
│   ├── processed/                     # Cleaned and transformed data
│   ├── code/                          # Analysis scripts (R, Stata, Python)
│   └── documentation/                 # Data dictionaries, codes
│
├── 05-analysis/
│   ├── preliminary_analysis.md        # Initial findings
│   ├── statistical_results.md         # Formal test results
│   └── robustness_checks.md           # Sensitivity analysis
│
├── 06-draft/
│   ├── abstract.md                    # Paper abstract
│   ├── introduction.md                # Introduction draft
│   ├── literature_review.md           # Literature review draft
│   ├── methodology.md                 # Methodology draft
│   ├── results.md                     # Results draft
│   ├── discussion.md                  # Discussion draft
│   └── conclusion.md                  # Conclusion draft
│
├── 07-final/
│   ├── full_manuscript.md             # Complete manuscript
│   ├── cover_letter.md                # If submitting to journal
│   └── supplementary_materials.md    # Additional appendices
│
├── 08-feedback/
│   ├── supervisor_comments.md         # Supervisor feedback
│   ├── peer_review.md                 # Peer review notes
│   └── revision_log.md                # Track changes
│
├── references/
│   └── references.bib                 # BibTeX citation file
│
└── .github/
    └── workflows/
        └── paper-build.yml            # Optional: auto-build PDF
```

---

<a name="topic-selection"></a>
## 2. Topic Selection Methodology

### 2.1 Topic Selection Framework

**Step 1: Identify Broad Research Areas**

Priority areas for International Economics and Trade research:

| Area | Example Topics | Key Theories |
|------|----------------|--------------|
| Trade Patterns | Bilateral trade flows, Regional integration effects | Gravity Model, Comparative Advantage |
| Trade Policy | Tariff impacts, Non-tariff barriers, Trade agreements | Industrial Organization, Political Economy |
| Exchange Rates | Currency valuation effects, Exchange rate regimes | Mundell-Fleming, Optimal Currency Areas |
| Economic Development | Trade and growth, Export-led development | Endogenous Growth Theory |
| Specialized Sectors | Services trade, Agricultural trade, Manufacturing | Specific Factors Model |

**Step 2: Narrow to Specific Research Questions**

Use the FINER criteria:
- **F**easible: Data available, methods accessible
- **I**nteresting: Genuinely curious about the question
- **N**ovel: Adds new perspective or replicates with new data
- **E**thical: No sensitive or problematic implications
- **R**elevant: Important to field or policy

### 2.2 Evaluation Criteria Matrix

| Criterion | Weight | Assessment Questions |
|-----------|--------|---------------------|
| Originality | 20% | Does it add new knowledge? Is replication with new data acceptable? |
| Data Availability | 20% | Can you access required data? Is it affordable? |
| Theoretical Contribution | 15% | Does it apply or extend theory? |
| Policy Relevance | 15% | Are findings useful for policymakers? |
| Methodological Feasibility | 15% | Can you complete analysis at undergraduate level? |
| Interest Level | 10% | Will you stay motivated through the process? |
| Scope Manageability | 5% | Can you complete in available time? |

### 2.3 Example Topic Proposals

**Strong Topic Example:**
> "The Impact of the Regional Comprehensive Economic Partnership (RCEP) on Bilateral Trade Flows between China and Southeast Asian Nations: A Gravity Model Analysis (2015-2023)"

*Why Strong:* Specific, data-accessible, theory-grounded, policy-relevant, manageable scope

**Weak Topic Example:**
> "International Trade and Economic Development"

*Why Weak:* Too broad, impossible to address comprehensively, no clear methodology

### 2.4 GitHub Activity: Topic Selection

Create your topic proposal file:

```markdown
# Topic Proposal: [Working Title]

## Research Question
[One clear, specific question]

## Broader Research Area
[Trade patterns / Trade policy / Exchange rates / etc.]

## Theoretical Framework
[Which theories will you apply?]

## Methodology Preview
[Qualitative / Quantitative / Mixed]

## Data Requirements
[What data do you need? Where will you obtain it?]

## Significance
[Why does this topic matter?]

## Supervisor Feedback
[Date and notes from supervisor discussion]
```

---

<a name="literature-review"></a>
## 3. Literature Review Framework

### 3.1 Source Identification Strategy

**Primary Academic Databases:**

| Database | Coverage | Best For |
|----------|----------|----------|
| JSTOR | Economics journals, older literature | Classical trade theory |
| Web of Science | Multi-disciplinary, citation tracking | Highly-cited foundational papers |
| Scopus | Broad coverage, modern interface | Recent publications |
| Google Scholar | Comprehensive, grey literature | Working papers, theses |
| RePEc | Economics-focused, open access | Working papers, economics preprints |
| SSRN | Pre-prints, rapid dissemination | Very recent research |

**Specialized Data Portals for Trade Research:**

| Portal | Content | Access |
|--------|---------|--------|
| WTO Data | Trade statistics, tariff profiles | Free registration |
| UN Comtrade | Bilateral trade flows | Free API access |
| World Bank WITS | Trade analysis, tariff data | Free |
| IMF Data | Balance of payments, exchange rates | Free |
| OECD Trade Data | OECD member trade statistics | Free |
| CEPII | Trade gravity variables, baryon database | Free |

### 3.2 Literature Search Protocol

**Step 1: Foundational Theory Search**
```
Search terms: "comparative advantage" OR "hecker-ohlin" OR "gravity model" 
+ "international trade" + "review"
```

**Step 2: Recent Advances Search**
```
Search terms: [specific topic] + "recent" OR "new evidence" + 2020..2026
```

**Step 3: Empirical Applications Search**
```
Search terms: [theory name] + "empirical" OR "estimation" + "gravity model" 
OR "panel data"
```

**Step 4: Policy Context Search**
```
Search terms: [policy instrument] + "trade impact" OR "welfare effects"
```

### 3.3 Source Evaluation Criteria

| Source Type | Evaluation Focus | Questions to Ask |
|-------------|------------------|------------------|
| Journal Article | Peer review quality | Is it in a top-tier journal? Who cited it? |
| Working Paper | Preliminary findings | Has it been published? What stage is it at? |
| Book Chapter | Comprehensive review | Is it foundational in the field? |
| Policy Report | Institutional authority | Is the source credible? What biases exist? |
| Thesis/Dissertation | Student work | Is it from a reputable program? |

**Quality Indicators:**
- Citation count (use Google Scholar)
- Journal ranking (AEA journal list, ABS ranking)
- Author reputation (reputed universities/institutions)
- Publication venue (peer-reviewed vs. working paper)

### 3.4 Literature Matrix Template

| Citation | Key Argument | Method | Data | Findings | Relevance | Notes |
|----------|--------------|--------|------|----------|-----------|-------|
| Author (Year) | Main thesis | Approach | Dataset | Results | High/Med/Low | Quotes, page #s |

### 3.5 Synthesis Organization

**Thematic Organization for Trade Papers:**

1. **Theoretical Foundations**
   - Classical trade theory (Smith, Ricardo)
   - Modern trade theory (Heckscher-Ohlin, Krugman)
   - Gravity model theory

2. **Empirical Evidence**
   - Trade flow determinants
   - Trade agreement effects
   - Trade and growth relationship

3. **Policy Context**
   - Trade liberalization effects
   - Protectionism impacts
   - Regional integration outcomes

4. **Research Gaps**
   - Unexplored contexts
   - Methodological limitations
   - Emerging trends

---

<a name="methodology"></a>
## 4. Research Methodology Selection

### 4.1 Methodology Decision Framework

```
METHODOLOGY SELECTION
│
├── Qualitative Approaches
│   ├── Case Study Analysis
│   │   ├── Single case (Yin approach)
│   │   └── Multiple cases (Stake approach)
│   ├── Comparative Analysis
│   │   ├── Most different systems
│   │   └── Most similar systems
│   └── Document Analysis
│
├── Quantitative Approaches
│   ├── Descriptive Analysis
│   │   ├── Trade composition analysis
│   │   └── Trend analysis
│   ├── Econometric Modeling
│   │   ├── Cross-sectional regression
│   │   ├── Panel data models
│   │   └── Gravity model estimation
│   └── Trade Intensity Analysis
│
└── Mixed Methods
    ├── Sequential explanatory
    └── Concurrent triangulation
```

### 4.2 Recommended Methods by Research Type

| Research Question Type | Recommended Method | Key Assumptions |
|------------------------|-------------------|-----------------|
| What are the determinants of trade flows? | Gravity model regression | Bilateral trade depends on GDP, distance, trade agreements |
| What is the effect of a trade agreement? | Difference-in-differences | Parallel trends assumption |
| How do tariffs affect imports? | Panel regression with fixed effects | Time-invariant unobserved heterogeneity |
| What explains trade patterns between countries? | Comparative case study | Contextual understanding required |
| How has a specific country's trade evolved? | Descriptive + trend analysis | Data accuracy |

### 4.3 Qualitative Methods for Trade Economics

**Case Study Protocol:**

1. **Case Selection:** Theoretical or typical case based on research question
2. **Data Collection:** Primary sources (interviews, documents) + secondary (reports, statistics)
3. **Analysis:** Within-case pattern identification
4. **Cross-case:** If multiple cases, identify regularities

**Example Case Study Topics:**
- Impact of Brexit on UK-EU trade
- Effects of US-China trade war on specific sectors
- RCEP implementation experiences

### 4.4 Quantitative Methods for Trade Economics

**Descriptive Statistics:**
```python
# Example: Trade composition analysis (Python pseudocode)
import pandas as pd
import matplotlib.pyplot as plt

# Calculate trade shares
data['export_share'] = data['exports'] / data['total_exports']
data['import_share'] = data['imports'] / data['total_imports']

# Herfindahl-Hirschman Index for concentration
hhi = (data['export_share'] ** 2).sum()

# Growth rates
data['export_growth'] = data['exports'].pct_change(periods=5)
```

**Gravity Model Estimation:**
```stata
* Panel gravity model estimation (Stata pseudocode)
xtset country pair year

* Baseline specification
xtreg ln_trade ln_gdp_o ln_gdp_d ln_distance, fe robust

* With trade agreement dummy
xtreg ln_trade ln_gdp_o ln_gdp_d ln_distance i.fta i.wto, fe robust

* Hausman-Taylor for time-varying endogenous regressors
xthtaylor ln_trade ln_gdp_o ln_gdp_d ln_distance, endog(fta) re
```

---

<a name="data-collection"></a>
## 5. Data Collection Protocols

### 5.1 International Trade Data Sources

**Primary Data Sources:**

| Source | URL | Variables | Format | Frequency |
|--------|-----|-----------|--------|-----------|
| UN Comtrade | comtrade.un.org | Bilateral trade flows (HS codes) | CSV, API | Monthly/Annual |
| WTO Statistics | data.wto.org | Trade profiles, tariffs | CSV, Web | Annual |
| World Bank WITS | wits.worldbank.org | Tariffs, trade flows | CSV, API | Annual |
| IMF BoP | data.imf.org | Balance of payments | CSV, API | Quarterly |
| OECD Trade | oecd.org | Trade in value added | CSV | Annual |
| CEPII | cepii.fr | Gravity variables, distances | CSV | Irregular |

**Secondary Data Sources:**

| Source | URL | Variables | Use Case |
|--------|-----|-----------|----------|
| World Bank WDI | data.worldbank.org | GDP, development indicators | Control variables |
| Penn World Table | https://pwt.website/ | PPP conversions, productivity | Standardization |
| Polity5 | Systemicpeace.org | Political regime type | Institutional controls |
| Fraser Economic Freedom | fraserinstitute.org | Economic freedom indices | Institutional quality |

### 5.2 Data Access Protocols

**UN Comtrade API Access:**

```python
import requests
import pandas as pd

# UN Comtrade API call example
def get_comtrade_data(reporter, partner, year, commodity_code='TOTAL'):
    base_url = "https://comtrade.un.org/api/refs/da/bulk"
    
    # For direct download, use:
    # https://comtrade.un.org/api/refs/da/bulk/{type}/{classification}/{frequency}
    # where type = 'c', classification = 'HS', frequency = 'M' or 'A'
    
    url = f"https://comtrade.un.org/api/publication/trade-flows/year/{year}"
    params = {
        'reporter': reporter,
        'partner': partner,
        'commoditycode': commodity_code,
        'format': 'csv'
    }
    
    response = requests.get(url, params=params)
    return pd.read_csv(response.text) if response.status_code == 200 else None
```

**World Bank API Access:**

```python
import wbdata
import pandas as pd
import datetime

# Set date range
date_range = datetime.datetime(2010, 1, 1), datetime.datetime(2023, 12, 31)

# Define indicators
indicators = {
    'NY.GDP.MKTP.CD': 'GDP_current_USD',
    'FP.CPI.TOTL.ZG': 'Inflation_rate',
    'SL.UEM.TOTL.ZS': 'Unemployment_rate'
}

# Get data
wbdata.get_dataframe(indicators, country='USA', date=date_range)
```

### 5.3 Data Quality Evaluation

| Quality Dimension | Checklist | Actions |
|-------------------|-----------|---------|
| Completeness | Missing values < 5%? | Imputation or exclusion |
| Consistency | Same definition across sources? | Standardize definitions |
| Accuracy | Reported values verified? | Cross-check with source |
| Timeliness | Data current enough? | Use most recent available |
| Comparability | Harmonized classification? | Use HS codes consistently |

### 5.4 Data Documentation Template

```markdown
# Data Source Documentation

## Dataset Name
[Official name of the dataset]

## Source
[Organization that produces it]

## URL
[Link to data portal]

## Variables Used
| Variable Name | Description | Unit | Time Period |
|---------------|-------------|------|-------------|
| | | | |

## Access Method
[How to obtain the data - API, download, etc.]

## Data Quality Notes
[Any limitations, missing values, adjustments made]

## Citation
[How to cite this data source]

## Last Accessed
[Date you downloaded/accessed the data]
```

---

<a name="data-analysis"></a>
## 6. Data Analysis Techniques

### 6.1 Descriptive Analysis

**Trade Concentration Measures:**

```python
import numpy as np

def calculate_hhi(export_shares):
    """Calculate Herfindahl-Hirschman Index"""
    return np.sum(export_shares ** 2)

def calculate_gini(export_values):
    """Calculate Gini coefficient for trade concentration"""
    # Implementation using numpy
    pass

def trade_diversification_index(exports, n_products=5):
    """Number of products accounting for 80% of exports"""
    sorted_exports = np.sort(exports)[::-1]
    cumulative = np.cumsum(sorted_exports) / np.sum(exports)
    return np.where(cumulative >= 0.8)[0][0] + 1
```

**Trade Complementarity:**

```python
def trade_complementarity(export_structure, import_structure):
    """
    Calculate Trade Complementarity Index (TCI)
    TCI = 100 - (0.5 * sum of |export_share - import_share|)
    """
    difference = np.abs(export_structure - import_structure)
    tci = 100 - (50 * np.sum(difference))
    return tci
```

### 6.2 Econometric Analysis

**Panel Data Regression:**

| Model Type | When to Use | Command (Stata) |
|------------|-------------|------------------|
| Fixed Effects | Unobserved time-invariant heterogeneity | `xtreg y x, fe` |
| Random Effects | Assume random individual effects | `xtreg y x, re` |
| Hausman-Taylor | Some x's are endogenous | `xthtaylor y x, endog(varlist)` |
| System GMM | Dynamic panel, endogenous regressors | `xtdpdsys y x, twostep` |

**Gravity Model Specifications:**

```
Basic:  ln(X_ij) = β₀ + β₁ln(Y_i) + β₂ln(Y_j) + β₃ln(D_ij) + ε_ij

Extended: ln(X_ij) = β₀ + β₁ln(Y_i) + β₂ln(Y_j) + β₃ln(D_ij) 
                      + β₄CONTIG_ij + β₅LANG_ij + β₆FTA_ij + ε_ij

Full:   ln(X_ijt) = β₀ + β₁ln(Y_it) + β₂ln(Y_jt) + β₃ln(D_ij) 
                      + β₄FTA_ijt + μ_i + λ_j + γ_t + ε_ijt
```

**Interpretation Guide:**

| Coefficient | Interpretation |
|-------------|----------------|
| β₁ = 0.8 | 1% increase in exporter GDP → 0.8% increase in exports |
| β₃ = -1.2 | 1% increase in distance → 1.2% decrease in trade |
| β₄ = 0.5 | Trade agreement increases bilateral trade by ~65% |

### 6.3 Robustness Testing Checklist

- [ ] Alternative model specifications (OLS vs. Poisson for zerotrade)
- [ ] Different time periods
- [ ] Alternative proxy variables
- [ ] Outlier exclusion
- [ ] Sub-sample analysis
- [ ] Instrumental variable estimation (if endogeneity concerns)

---

<a name="theory"></a>
## 7. Theoretical Framework Application

### 7.1 Key Theoretical Frameworks

**1. Ricardian Comparative Advantage (1817)**

| Element | Description |
|---------|-------------|
| Core Insight | Countries specialize in goods where they have lower opportunity cost |
| Key Prediction | Trade benefits all countries even if one is absolutely more efficient |
| Testable Hypothesis | Countries export goods in which they are relatively more productive |
| Limitations | Assumes single factor of production, no transportation costs |

**2. Heckscher-Ohlin Model (1919, 1933)**

| Element | Description |
|---------|-------------|
| Core Insight | Trade patterns determined by factor endowments (labor, capital, land) |
| Key Prediction | Countries export goods intensive in their abundant factors |
| Testable Hypothesis | Capital-abundant countries export capital-intensive goods |
| Extensions | Factor Price Equalization Theorem, Stolper-Samuelson |

**3. Gravity Model (1962-present)**

| Element | Description |
|---------|-------------|
| Core Insight | Trade flows proportional to economic mass, inversely proportional to distance |
| Equation | X_ij = A × (Y_i × Y_j) / D_ij |
| Key Prediction | Larger economies trade more; distance reduces trade |
| Extensions | Anderson & van Wincoop (2003) multilateral resistance terms |

**4. New Trade Theory (Krugman, 1980)**

| Element | Description |
|---------|-------------|
| Core Insight | Economies of scale and monopolistic competition shape trade |
| Key Prediction | Intra-industry trade between similar countries |
| Testable Hypothesis | Countries with similar factor endowments still trade due to scale economies |
| Implications | Strategic trade policy may be justified |

### 7.2 Theory Application Guidelines

**For Each Theory Used:**

1. **State the Theory Clearly**
   - Who developed it and when
   - Core assumptions
   - Key predictions

2. **Connect to Your Research Question**
   - Which aspects of the theory are you testing?
   - Why is this theory appropriate?

3. **Operationalize Theoretical Concepts**
   - How do you measure "factor abundance"?
   - What proxy captures "trade costs"?

4. **Discuss Findings in Theory Context**
   - Are results consistent with theory?
   - Where do results diverge?
   - What might explain divergence?

### 7.3 Theory Integration Example

**Weak Integration:**
> "This paper uses the gravity model to analyze trade between countries."

**Strong Integration:**
> "This paper tests whether bilateral trade flows conform to the gravity model's prediction that trade is proportional to economic mass (measured by GDP) and inversely related to trade costs (proxied by geographic distance and trade agreement status). Following Anderson & van Wincoop (2003), we include multilateral resistance terms to account for the relative trade openness of each country. The gravity model predicts a coefficient of approximately 1 on the GDP variables and -1 on distance."

---

<a name="writing"></a>
## 8. Academic Writing Conventions

### 8.1 Paper Structure Requirements

**Standard Structure for International Economics Papers:**

```
1. Title (clear, specific, < 15 words)
   ↓
2. Abstract (150-250 words)
   - Context/Problem (1 sentence)
   - Research Question (1 sentence)
   - Method (1-2 sentences)
   - Key Findings (1-2 sentences)
   - Main Conclusion (1 sentence)
   ↓
3. Introduction (~1000 words)
   - Context and background
   - Research question and motivation
   - Preview of approach
   - Paper structure roadmap
   ↓
4. Literature Review (~1500-2000 words)
   - Theoretical foundations
   - Empirical evidence
   - Research gap identification
   ↓
5. Theoretical Framework (~500-1000 words)
   - Key theories explained
   - How theory guides hypothesis
   ↓
6. Methodology (~1000-1500 words)
   - Data description
   - Model specification
   - Estimation approach
   ↓
7. Results (~1000-1500 words)
   - Descriptive statistics
   - Main regression results
   - Robustness checks
   ↓
8. Discussion (~1000-1500 words)
   - Interpretation of findings
   - Comparison with literature
   - Policy implications
   ↓
9. Conclusion (~500-750 words)
   - Summary of contributions
   - Limitations
   - Future research directions
   ↓
10. References
    ↓
11. Appendices (if needed)
```

### 8.2 Citation Style Guidelines

**APA Format for Trade Economics:**

**In-text citation:**
- One author: (Ricardo, 1817)
- Two authors: (Ricardo, 1817; Smith, 1776)
- Three or more: (Ricardo et al., 1817)
- Direct quote: (Ricardo, 1817, p. 67)

**Reference list entry:**
```
Author, A. A., & Author, B. B. (Year). Title of article. 
    Title of Periodical, volume(issue), pages. https://doi.org/xxxxx
```

### 8.3 Academic Writing Rules

**DO:**
- Use precise economic terminology
- State hypotheses before presenting results
- Discuss both statistical and economic significance
- Acknowledge limitations honestly
- Connect empirical findings to theory
- Use tables for regression results
- Cite primary sources

**DON'T:**
- Use informal language ("a lot," "tons of")
- Make claims without evidence
- Overstate findings ("proves," "demonstrates definitively")
- Use jargon without explanation
- Ignore contradictory evidence
- Rely on secondary sources without checking originals

### 8.4 Economic Writing Formality Guide

| Informal | Formal Alternative |
|----------|-------------------|
| a lot of | a substantial proportion of |
| tons of | significantly more than |
| stuff | factors, variables |
| trying to see if | investigating whether |
| pretty big | substantially large |
| weird | unexpected, anomalous |

---

<a name="github"></a>
## 9. GitHub Integration

### 9.1 Repository Setup Protocol

**Step 1: Create Repository**

```bash
# Create new repository on GitHub, then clone locally
git clone https://github.com/username/research-paper.git
cd research-paper

# Create directory structure
mkdir -p 01-topic-selection 02-literature-review 03-methodology \
         04-data/raw 04-data/processed 04-data/code \
         05-analysis 06-draft 07-final 08-feedback references
```

**Step 2: Initialize with README**

```markdown
# Research Paper: [Title]

## Overview
[Brief description of research project]

## Research Question
[Central question being investigated]

## Progress
- [x] Topic Selection
- [ ] Literature Review
- [ ] Methodology
- [ ] Data Collection
- [ ] Analysis
- [ ] Writing
- [ ] Revision

## Timeline
| Phase | Target Date | Status |
|-------|-------------|--------|
| Topic Selection | YYYY-MM-DD | Completed |
| Literature Review | YYYY-MM-DD | In Progress |

## Supervisor
[Supervisor name and contact]

## License
[Specify academic integrity and licensing terms]
```

**Step 3: Version Control Workflow**

```bash
# Daily workflow
git add .                                   # Stage changes
git commit -m "Add gravity model estimates"  # Commit with message
git push origin main                        # Push to remote

# Create milestone branch for major revisions
git checkout -b draft-revision-2
git merge main
git push origin draft-revision-2
```

### 9.2 Template Files

**Abstract Template:**
```markdown
# Abstract

[150-250 words]

**Keywords:** [5-7 keywords]

---

**JEL Classification:** [JEL codes - e.g., F10, F14, F15]

*[Back to main manuscript](06-draft/full_manuscript.md)*
```

**Introduction Template:**
```markdown
# 1. Introduction

## 1.1 Background and Context
[2-3 paragraphs establishing the economic context and importance]

## 1.2 Research Question
[State the specific research question clearly]

## 1.3 Motivation and Significance
[Why is this question important? What gap does it fill?]

## 1.4 Preview of Approach
[Brief description of methodology and data]

## 1.5 Paper Structure
[The rest of the paper is organized as follows...]
```

**Literature Review Template:**
```markdown
# 2. Literature Review

## 2.1 Theoretical Foundations
### 2.1.1 [Theory Name 1]
[Explain theory, cite foundational works]

### 2.1.2 [Theory Name 2]
[Explain theory, cite foundational works]

## 2.2 Empirical Evidence
### 2.2.1 [Theme 1]
[Review empirical studies]

### 2.2.2 [Theme 2]
[Review empirical studies]

## 2.3 Research Gap
[Identify what is missing from existing literature]

## 2.4 Hypotheses
[State formal hypotheses based on theory and gap]
```

### 9.3 Collaborative Features

**Issue Tracking for Feedback:**

```markdown
# Research Paper Issues

## Supervisor Meeting Notes
- [ ] Meeting 1: [Date]
  - [Feedback points]
  - [Action items]

## Peer Review
- [ ] Round 1
  - [Reviewer 1 comments]
  - [Reviewer 2 comments]

## Self-Review Checklist
- [ ] Clear research question?
- [ ] Theory properly applied?
- [ ] Methodology sound?
- [ ] Results interpreted correctly?
- [ ] Limitations acknowledged?
```

**Project Board for Progress:**

Use GitHub Projects with columns:
- Backlog
- In Progress
- In Review
- Completed

---

<a name="citations"></a>
## 10. Citation Management

### 10.1 Citation Style for Trade Economics

**APA 7th Edition (Most Common)**

**Journal Article:**
```
Author, A. A., & Author, B. B. (Year). Title of article. 
    Journal Name, Volume(Issue), page–page. 
    https://doi.org/xxxxx
```

**Example:**
```
Eichengreen, B., & Bayoumi, T. (1994). The geographical dimensions 
    of currency contagion. International Organization, 48(3), 479-510.
    https://doi.org/10.1017/S0020818300028288
```

**Book:**
```
Author, A. A. (Year). Title of book (Edition ed.). Publisher.
```

**Book Chapter:**
```
Author, A. A. (Year). Title of chapter. In B. B. Editor (Ed.), 
    Title of book (pp. xx–yy). Publisher.
```

**Working Paper:**
```
Author, A. A. (Year). Title of working paper (Working Paper No. XXX). 
    Institution. URL
```

**Data Source:**
```
Organization. (Year). Title of dataset. URL
```

### 10.2 BibTeX Template

```bibtex
@article{eichengreen1994geographical,
  author = {Eichengreen, Barry and Bayoumi, Tamim},
  title = {The Geographical Dimensions of Currency Contagion},
  journal = {International Organization},
  volume = {48},
  number = {3},
  pages = {479--510},
  year = {1994},
  doi = {10.1017/S0020818300028288}
}

@book{ricardo1817principles,
  author = {Ricardo, David},
  title = {Principles of Political Economy and Taxation},
  year = {1817},
  publisher = {John Murray}
}

@misc{wto_data_2024,
  author = {World Trade Organization},
  title = {World Trade Statistical Review 2024},
  year = {2024},
  howpublished = {Online},
  url = {https://www.wto.org/english/res_e/statis_e/wts2024_e.pdf},
  note = {Accessed: 2024-01-15}
}
```

### 10.3 Citation Tracking Matrix

| Paper | Key Finding | Relevance to My Paper | How I'll Use It |
|-------|-------------|----------------------|------------------|
| Author (Year) | | | |

---

<a name="progress"></a>
## 11. Progress Tracking

### 11.1 Research Timeline Template

```markdown
# Research Paper Timeline

## Phase 1: Topic Selection (Week 1-2)
- [ ] Identify broad research area
- [ ] Conduct preliminary literature scan
- [ ] Narrow to specific question
- [ ] Write topic proposal
- [ ] Obtain supervisor approval

## Phase 2: Literature Review (Week 3-6)
- [ ] Complete systematic search
- [ ] Organize sources in reference manager
- [ ] Complete literature matrix
- [ ] Draft literature review
- [ ] Submit draft to supervisor

## Phase 3: Methodology (Week 7-8)
- [ ] Finalize methodology choice
- [ ] Obtain/collect data
- [ ] Prepare data documentation
- [ ] Write methodology section

## Phase 4: Analysis (Week 9-12)
- [ ] Run preliminary analysis
- [ ] Complete main analysis
- [ ] Conduct robustness checks
- [ ] Draft results section

## Phase 5: Writing (Week 13-15)
- [ ] Draft introduction
- [ ] Complete discussion
- [ ] Write conclusion
- [ ] Integrate all sections
- [ ] Format references

## Phase 6: Revision (Week 16-18)
- [ ] Address supervisor feedback
- [ ] Peer review
- [ ] Final proofreading
- [ ] Submit
```

### 11.2 Milestone Checklist

**Pre-Submission Checklist:**
- [ ] Research question clearly stated
- [ ] Literature review comprehensive and current
- [ ] Theory properly integrated
- [ ] Data sources documented
- [ ] Methodology appropriate and explained
- [ ] Results statistically valid
- [ ] Findings interpreted in context
- [ ] Limitations acknowledged
- [ ] References properly formatted
- [ ] Plagiarism check completed
- [ ] Proofread for grammar and style
- [ ] Supervisor approved final version

---

<a name="examples"></a>
## 12. Example Papers and Resources

### 12.1 Recommended Reading List

**Foundational Trade Theory:**
1. Ricardo, D. (1817). Principles of Political Economy and Taxation.
2. Heckscher, E. (1919). The effect of foreign trade on the distribution of income.
3. Ohlin, B. (1933). Interregional and International Trade.
4. Krugman, P. (1980). Scale economies, product differentiation, and the pattern of trade.
5. Anderson, J., & van Wincoop, E. (2003). Gravity with gravitas: A solution to the border puzzle.

**Gravity Model Applications:**
1. Tinbergen, J. (1962). Shaping the World Economy.
2. Frankel, J. (1997). Regional Trading Blocs.
3. Rose, A. (2004). Do we really know that the WTO increases trade?

**Trade and Development:**
1. Dollar, D. (1992). Outward-oriented developing economies really do grow more rapidly.
2. Frankel, J., & Romer, D. (1999). Does trade cause growth?

### 12.2 Example Undergraduate Paper Structures

**Example 1: Trade Agreement Impact Study**

```
Title: "The Effect of RCEP on Bilateral Trade Flows: A Gravity Model Analysis"

Structure:
1. Introduction - Policy context of RCEP, research question
2. Literature Review - Gravity model theory, RCEP studies
3. Theoretical Framework - Extended gravity model with FTA terms
4. Methodology - Panel data approach, data sources
5. Results - Main estimates, robustness checks
6. Discussion - Policy implications, limitations
7. Conclusion - Summary, future research
```

**Example 2: Exchange Rate and Trade Study**

```
Title: "Exchange Rate Volatility and Export Performance: Evidence from Asian Economies"

Structure:
1. Introduction - Export dependency in Asia, question of volatility
2. Literature Review - Exchange rate effects, trade literature
3. Theoretical Framework - Marshall-Lerner condition, J-curve
4. Methodology - Panel regression, volatility measures
5. Results - Main findings, country-specific effects
6. Discussion - Policy implications for exporters
7. Conclusion - Key takeaways
```

### 12.3 Common Pitfalls to Avoid

| Pitfall | Description | Prevention |
|---------|-------------|------------|
| Overambitious scope | Trying to cover too many topics | Narrow focus early |
| Weak theory connection | Empirical work without theory | Link each hypothesis to theory |
| Poor data quality | Using questionable data | Verify sources, document limitations |
| Ignoring endogeneity | Causal claims without identification | Use appropriate methods |
| Over-interpreting results | Small effects as important | Discuss economic significance |
| Missing literature | Replicating existing work | Comprehensive literature review |
| Citation errors | Incorrect references | Use reference manager, double-check |

---

## Quick Reference Commands

### Git Workflow
```bash
# Initialize repository
git init

# Create working branch
git checkout -b working-draft

# Stage and commit changes
git add filename.md
git commit -m "Descriptive commit message"

# Push to remote
git push origin working-draft

# Merge after review
git checkout main
git merge working-draft
```

### Data Download Commands
```bash
# Clone data repository (if using separate data repo)
git clone https://github.com/username/trade-data.git

# Update data
git pull origin main
```

---

## Invocation Guidelines

**Use this skill when:**
- Starting a new research paper in International Economics and Trade
- Conducting a literature review on trade topics
- Selecting or refining a research topic
- Choosing and applying research methodology
- Collecting or analyzing international trade data
- Writing any section of a research paper
- Needing guidance on trade economics theories
- Setting up GitHub for research version control
- Formatting citations in APA style

**Skill Level:** Undergraduate
**Last Updated:** 2026
