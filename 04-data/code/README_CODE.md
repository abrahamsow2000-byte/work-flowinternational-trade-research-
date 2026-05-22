# International Economics Research - Data Pipeline

## Overview

This repository contains a comprehensive Python system for managing research data and literature for international economics papers. The system includes three main components:

1. **Data Availability Checker** - Verifies data source accessibility before retrieval
2. **Literature Review Fetcher** - Retrieves and filters academic papers
3. **Iterative Improvement System** - Analyzes results and optimizes the process

## Installation

```bash
# Clone repository (if needed)
# cd work-flowinternational-trade-research-

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Quick Start - Full Pipeline

```bash
cd 04-data/code
python research_pipeline.py --init --pipeline
```

### Individual Components

#### 1. Data Availability Checker

```bash
python data_availability_checker.py
```

This checks if your required data sources and research files are available.

#### 2. Literature Review Fetcher

```bash
python literature_fetcher.py
```

Fetches and filters academic papers based on your research topic.

#### 3. Iterative Improvement System

```bash
python iterative_improvement.py
```

Analyzes your retrieval process and suggests optimizations.

## Components

### Data Availability Checker

Features:
- Pre-fetch validation checks
- Data source availability testing
- Research file verification
- Recovery plan generation
- Comprehensive logging

Usage:

```python
from data_availability_checker import DataAvailabilityChecker

checker = DataAvailabilityChecker("research_requirements.json")
report = checker.validate_research_readiness()
recovery_plan = checker.generate_recovery_plan()
```

### Literature Review Fetcher

Features:
- Simulated search for academic papers (with API integration ready)
- Relevance filtering based on keywords/abstracts
- Quality assessment (citations, journal reputation)
- Literature matrix generation
- Results in JSON and Markdown

Usage:

```python
from literature_fetcher import LiteratureReviewFetcher, SearchParameters

fetcher = LiteratureReviewFetcher()
params = SearchParameters(
    query="RCEP trade gravity model",
    keywords=["RCEP", "gravity model"]
)
papers = fetcher.fetch_and_filter_literature(params)
```

### Iterative Improvement System

Features:
- Performance metrics collection
- Issue identification
- Improvement suggestions
- Optimization testing
- Optimization history tracking

Usage:

```python
from iterative_improvement import IterativeImprovementSystem

system = IterativeImprovementSystem()
iteration = system.run_iteration(
    availability_checker=checker,
    literature_fetcher=fetcher
)
report = system.generate_optimization_report()
```

## Project Structure

```
04-data/code/
├── data_availability_checker.py
├── literature_fetcher.py
├── iterative_improvement.py
├── research_pipeline.py
├── requirements.txt
└── README_CODE.md
```

## Integrations

The system is designed to work with:

- Google Scholar (via scholarly library)
- Semantic Scholar API
- World Bank API
- UN Comtrade API
- WTO Data API
- CEPII datasets

## Example Workflow

1. **Initialize research** - Define your topic, data sources, and research question
2. **Check availability** - Verify that required data sources are accessible
3. **Fetch literature** - Search and filter academic papers on your topic
4. **Analyze & improve** - Run the iterative optimizer to enhance the process
5. **Save & review** - Review results in generated reports and literature matrix

## Logs & Outputs

The system generates various files:

- `research_retrieval.log` - Main log file
- `availability_report_*.json` - Availability check results
- `literature_search_*.json` - Literature search results
- `iteration_*.json` - Optimization iteration history
- `optimization_report_*.txt` - Optimization summary

## Requirements

- Python 3.8+
- requests
- pandas (optional, for advanced data handling)
- scholarly (optional, for real Google Scholar integration)
- scikit-learn (optional, for advanced filtering)

## Configuration

Customize behavior by modifying:
- `research_requirements.json` - Data source definitions
- Search parameters in code
- Optimization priorities

## Troubleshooting

Check log files for details:
- `data_checker.log`
- `literature_fetcher.log`
- `improvement_system.log`
- `research_retrieval.log`

## Contributing

Add your research data retrieval code here!

## License

For academic research purposes.
