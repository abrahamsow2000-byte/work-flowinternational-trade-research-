#!/usr/bin/env python3
"""
Main Entry Point for International Economics Research Data Retrieval System
Integrates all three components:
1. Data Availability Checker
2. Literature Review Fetcher
3. Iterative Improvement System
"""

import logging
import sys
from pathlib import Path
import json
from datetime import datetime
import argparse

# Import our modules
from data_availability_checker import (
    DataAvailabilityChecker,
    ResearchRequirements,
    DataSourceRequirement
)
from literature_fetcher import (
    LiteratureReviewFetcher,
    SearchParameters,
    PaperType,
    SourceQuality
)
from iterative_improvement import (
    IterativeImprovementSystem,
    OptimizationType
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('research_retrieval.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class ResearchDataPipeline:
    """
    Main pipeline integrating all three components:
    - Data availability checking
    - Literature fetching
    - Iterative improvement
    """
    
    def __init__(self):
        self.availability_checker = DataAvailabilityChecker()
        self.literature_fetcher = LiteratureReviewFetcher()
        self.improvement_system = IterativeImprovementSystem()
        
        logger.info("=== Research Data Pipeline initialized")
    
    def initialize_research_project(self,
                               topic: str,
                               research_question: str,
                               data_sources: list,
                               keywords: list) -> bool:
        """
        Initialize a complete research project with all components.
        
        Args:
            topic: Research topic
            research_question: Research question
            data_sources: List of data source specifications
            keywords: Search keywords
        """
        print("\n=== Initializing Research Project ===")
        print(f"Topic: {topic}")
        print(f"Question: {research_question}")
        
        # Set up requirements
        requirements = ResearchRequirements(
            topic=topic,
            research_question=research_question,
            required_files=[
                "01-topic-selection/topic_proposal.md",
                "03-methodology/data_sources.md"
            ]
        )
        
        # Add data sources
        for source in data_sources:
            requirements.data_sources.append(source)
        
        self.availability_checker.requirements = requirements
        self.availability_checker.save_requirements("research_requirements.json")
        
        print("\n✓ Research requirements initialized")
        print(f"✓ {len(data_sources)} data sources configured")
        
        return True
    
    def run_full_pipeline(self,
                       search_query: str,
                       keywords: list,
                       run_iterations: int = 3) -> dict:
        """
        Run the complete research data pipeline.
        
        Args:
            search_query: Literature search query
            keywords: List of search keywords
            run_iterations: Number of optimization iterations
        
        Returns:
            Pipeline execution results
        """
        print("\n=== Running Research Data Pipeline ===")
        print(f"Search query: {search_query}")
        print(f"Number of optimization iterations: {run_iterations}")
        
        results = {
            'started_at': datetime.now().isoformat(),
            'components': {},
            'success': False
        }
        
        # Step 1: Data availability check
        print("\n--- Step 1: Data Availability Check")
        try:
            availability_report = self.availability_checker.validate_research_readiness()
            results['components']['availability'] = availability_report
            print("  ✓ Availability check complete")
        except Exception as e:
            print(f"  ⚠️ {str(e)}")
        
        # Step 2: Literature review fetching
        print("\n--- Step 2: Literature Review Fetching")
        try:
            search_params = SearchParameters(
                query=search_query,
                keywords=keywords,
                years=(2000, 2026),
                max_results=30,
                min_citations=10
            )
            papers = self.literature_fetcher.fetch_and_filter_literature(search_params)
            self.literature_fetcher.save_literature_results(papers)
            self.literature_fetcher.update_literature_matrix(papers)
            
            results['components']['literature'] = {
                'total_found': len(papers),
                'high_quality': sum(1 for p in papers if p.quality_score.value >= 3),
                'high_relevance': sum(1 for p in papers if p.relevance_score > 0.7)
            }
            print(f"  ✓ Found {len(papers)} relevant papers")
        except Exception as e:
            print(f"  ⚠️ {str(e)}")
        
        # Step 3: Iterative improvement
        print("\n--- Step 3: Iterative Improvement")
        for i in range(run_iterations):
            print(f"\n-- Iteration {i+1}/{run_iterations}")
            try:
                iteration = self.improvement_system.run_iteration(
                    availability_checker=self.availability_checker,
                    literature_fetcher=self.literature_fetcher
                )
                
                results['components']['improvement'] = {
                    'iterations_completed': i+1,
                    'last_improvements': iteration.improvements_made
                }
                print(f"  ✓ Iteration {i+1} complete")
            except Exception as e:
                print(f"  ⚠️ {str(e)}")
        
        # Generate final report
        report_path = self.improvement_system.generate_optimization_report()
        
        # Final results
        results['success'] = True
        results['completed_at'] = datetime.now().isoformat()
        
        print("\n=== Pipeline Complete ===")
        print(f"Report saved to: {report_path}")
        
        return results
    
    def get_status_summary(self) -> dict:
        """Get a summary of pipeline status."""
        summary = {
            'components': {
                'data_availability': "Ready" if self.availability_checker.requirements else "Not initialized",
                'literature_fetcher': "Ready",
                'improvement_system': "Ready"
            },
            'suggestions_count': len(self.improvement_system.suggestions),
            'history_count': len(self.improvement_system.history),
            'papers_count': len(self.literature_fetcher.papers)
        }
        
        return summary


def main():
    """Main function for command-line usage."""
    
    parser = argparse.ArgumentParser(
        description='International Economics Research Data Pipeline'
    )
    
    parser.add_argument('--init', action='store_true', help='Initialize new research project')
    parser.add_argument('--topic', help='Research topic', default='RCEP and Trade Flows')
    parser.add_argument('--question', help='Research question',
                      default='What is the impact of RCEP on bilateral trade flows?')
    parser.add_argument('--query', help='Literature search query',
                      default='RCEP trade agreement gravity model')
    parser.add_argument('--iterations', type=int, default=2,
                      help='Number of optimization iterations')
    parser.add_argument('--status', action='store_true',
                      help='Show pipeline status')
    parser.add_argument('--pipeline', action='store_true',
                      help='Run full pipeline')
    
    args = parser.parse_args()
    
    print("\n" + "="*80)
    print("International Economics Research - Data Pipeline")
    print("="*80)
    
    # Initialize pipeline
    pipeline = ResearchDataPipeline()
    
    if args.status:
        print("\n=== Pipeline Status ===")
        status = pipeline.get_status_summary()
        for key, value in status.items():
            print(f"  {key}: {value}")
        return
    
    if args.init:
        # Example data sources
        data_sources = [
            DataSourceRequirement(
                name="UN Comtrade",
                url="https://comtrade.un.org/api/refs/da/bulk",
                variables=["bilateral_trade", "commodity_codes"],
                required=True,
                priority=1
            ),
            DataSourceRequirement(
                name="World Bank WDI",
                url="https://api.worldbank.org/v2",
                variables=["GDP", "population"],
                required=True,
                priority=1
            ),
            DataSourceRequirement(
                name="CEPII Gravity",
                url="https://www.cepii.fr/CEPII/fr/bdd_modele/bdd_modele_presentation.asp?id=8",
                variables=["distance", "contiguity"],
                required=True,
                priority=2,
                access_method="download"
            )
        ]
        
        pipeline.initialize_research_project(
            topic=args.topic,
            research_question=args.question,
            data_sources=data_sources,
            keywords=["RCEP", "trade", "gravity model", "international trade"]
        )
        print("\nInitialization complete!")
    
    if args.pipeline:
        keywords = ["RCEP", "trade agreement", "gravity model", "bilateral trade"]
        
        pipeline.run_full_pipeline(
            search_query=args.query,
            keywords=keywords,
            run_iterations=args.iterations
        )
    
    elif not args.init and not args.status:
        print("Use --init, --pipeline, or --status")
        print("\nExample: python research_pipeline.py --init --pipeline")


if __name__ == "__main__":
    main()
