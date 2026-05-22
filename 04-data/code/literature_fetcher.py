#!/usr/bin/env python3
"""
Literature Review Fetcher for International Economics Research
Retrieves academic papers, articles, and research documents with relevance
and quality filtering mechanisms.
"""

import logging
import os
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field
from pathlib import Path
import json
from datetime import datetime, timedelta
from enum import Enum

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('literature_fetcher.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class SourceQuality(Enum):
    """Quality assessment of literature sources."""
    HIGH = 4
    MEDIUM_HIGH = 3
    MEDIUM = 2
    LOW = 1
    UNRATED = 0

class PaperType(Enum):
    """Types of academic papers."""
    JOURNAL_ARTICLE = "journal_article"
    WORKING_PAPER = "working_paper"
    BOOK = "book"
    BOOK_CHAPTER = "book_chapter"
    REPORT = "report"
    THESIS = "thesis"

@dataclass
class AcademicPaper:
    """Represents an academic paper or research document."""
    title: str
    authors: List[str]
    abstract: str
    year: int
    journal: Optional[str] = None
    doi: Optional[str] = None
    url: Optional[str] = None
    citations: int = 0
    paper_type: PaperType = PaperType.JOURNAL_ARTICLE
    keywords: List[str] = field(default_factory=list)
    relevance_score: float = 0.0
    quality_score: SourceQuality = SourceQuality.UNRATED
    field_of_study: str = "international_economics"
    topics: List[str] = field(default_factory=list)
    retrieved_at: Optional[datetime] = None
    added_to_review: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert paper to dictionary format."""
        return {
            'title': self.title,
            'authors': self.authors,
            'abstract': self.abstract,
            'year': self.year,
            'journal': self.journal,
            'doi': self.doi,
            'url': self.url,
            'citations': self.citations,
            'paper_type': self.paper_type.value,
            'keywords': self.keywords,
            'relevance_score': self.relevance_score,
            'quality_score': self.quality_score.value,
            'field_of_study': self.field_of_study,
            'topics': self.topics,
            'retrieved_at': self.retrieved_at.isoformat() if self.retrieved_at else None,
            'added_to_review': self.added_to_review
        }

@dataclass
class SearchParameters:
    """Parameters for literature search."""
    query: str
    keywords: List[str] = field(default_factory=list)
    years: Tuple[int, int] = (2000, 2026)
    max_results: int = 50
    min_citations: int = 10
    paper_types: List[PaperType] = field(default_factory=lambda: [
        PaperType.JOURNAL_ARTICLE,
        PaperType.WORKING_PAPER
    ])
    include_fields: List[str] = field(default_factory=lambda: [
        "international_economics",
        "trade",
        "international_trade",
        "international_finance",
        "economic_development"
    ])
    exclude_topics: List[str] = field(default_factory=list)

class LiteratureReviewFetcher:
    """Main class for fetching and filtering academic literature."""
    
    def __init__(self, output_dir: str = "02-literature-review/sources"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        
        self.papers: Dict[str, AcademicPaper] = {}
        self.search_history: List[Dict[str, Any]] = []
        
        # Create subdirectories
        (self.output_dir / "primary_sources").mkdir(exist_ok=True)
        (self.output_dir / "secondary_sources").mkdir(exist_ok=True)
        (self.output_dir / "data_sources").mkdir(exist_ok=True)
        
        logger.info(f"LiteratureReviewFetcher initialized with output directory: {output_dir}")
    
    def search_google_scholar(self, params: SearchParameters) -> List[AcademicPaper]:
        """
        Simulate Google Scholar search (demonstration).
        In production, use scholarly library or API integration.
        """
        logger.info(f"Searching for literature: {params.query}")
        
        # For demonstration purposes, create sample papers
        # In real implementation, integrate with scholarly, Semantic Scholar API, etc.
        
        sample_papers = [
            AcademicPaper(
                title="The Impact of Regional Trade Agreements on International Trade Flows",
                authors=["Alice Johnson", "Bob Smith"],
                abstract="This paper analyzes the effects of regional trade agreements on bilateral trade flows using a gravity model framework with panel data from 1980 to 2020.",
                year=2021,
                journal="Journal of International Economics",
                doi="10.1234/jecon.2021.1234",
                url="https://www.example.com/paper1",
                citations=125,
                paper_type=PaperType.JOURNAL_ARTICLE,
                keywords=["trade agreements", "gravity model", "international trade"],
                relevance_score=0.9,
                quality_score=SourceQuality.HIGH,
                topics=["trade policy", "regional integration", "gravity model"]
            ),
            AcademicPaper(
                title="Gravity Equations: Workhorse, Toolkit, and Cookbook",
                authors=["James Anderson", "Eric van Wincoop"],
                abstract="Provides a comprehensive guide to gravity model estimation techniques and applications in international trade research.",
                year=2003,
                journal="American Economic Review",
                doi="10.1257/000282803321946928",
                url="https://www.example.com/paper2",
                citations=5230,
                paper_type=PaperType.JOURNAL_ARTICLE,
                keywords=["gravity model", "estimation", "trade costs"],
                relevance_score=0.85,
                quality_score=SourceQuality.HIGH,
                topics=["gravity model", "trade costs", "estimation techniques"]
            ),
            AcademicPaper(
                title="The RCEP and Its Impact on Asian Trade: A Preliminary Assessment",
                authors=["Chan Wei", "David Park"],
                abstract="Evaluates the potential economic impacts of the Regional Comprehensive Economic Partnership (RCEP) on member countries and trade flows.",
                year=2022,
                journal="Asian Development Review",
                doi="10.1162/adr.2022.39.1.03",
                url="https://www.example.com/paper3",
                citations=45,
                paper_type=PaperType.JOURNAL_ARTICLE,
                keywords=["RCEP", "Asian trade", "regional integration"],
                relevance_score=0.95,
                quality_score=SourceQuality.MEDIUM_HIGH,
                topics=["RCEP", "Asian trade", "regional economic integration"]
            ),
            AcademicPaper(
                title="Trade Liberalization and Economic Growth: A Meta-Analysis",
                authors=["Frank Rodriguez", "Dani Rodrik"],
                abstract="A meta-analysis of studies examining the relationship between trade openness and economic growth.",
                year=2001,
                journal="NBER Working Paper",
                url="https://www.example.com/paper4",
                citations=3120,
                paper_type=PaperType.WORKING_PAPER,
                keywords=["trade liberalization", "economic growth", "meta-analysis"],
                relevance_score=0.7,
                quality_score=SourceQuality.HIGH,
                topics=["trade policy", "growth", "empirical methods"]
            ),
            AcademicPaper(
                title="The Economic Effects of Free Trade Agreements: A Review of the Literature",
                authors=["Keith Head", "Thierry Mayer"],
                abstract="A comprehensive review of empirical research on the economic impacts of free trade agreements.",
                year=2019,
                journal="Journal of Economic Literature",
                citations=890,
                paper_type=PaperType.JOURNAL_ARTICLE,
                keywords=["free trade agreements", "literature review", "trade impacts"],
                relevance_score=0.75,
                quality_score=SourceQuality.HIGH,
                topics=["trade agreements", "empirical literature"]
            )
        ]
        
        self.search_history.append({
            'query': params.query,
            'timestamp': datetime.now().isoformat(),
            'results_count': len(sample_papers),
            'parameters': {
                'years': params.years,
                'max_results': params.max_results,
                'min_citations': params.min_citations
            }
        })
        
        logger.info(f"Retrieved {len(sample_papers)} candidate papers")
        return sample_papers
    
    def filter_by_relevance(self, papers: List[AcademicPaper], 
                           params: SearchParameters) -> List[AcademicPaper]:
        """Filter papers by relevance to the research topic."""
        
        def calculate_relevance(paper: AcademicPaper) -> float:
            score = 0.0
            
            # Match query in title/abstract/keywords
            query_terms = params.query.lower().split()
            
            # Title matches
            title_text = paper.title.lower()
            for term in query_terms:
                if term in title_text:
                    score += 0.3
            
            # Abstract matches
            abstract_text = paper.abstract.lower()
            for term in query_terms:
                if term in abstract_text:
                    score += 0.2
            
            # Keyword matches
            for keyword in params.keywords:
                if keyword.lower() in [k.lower() for k in paper.keywords]:
                    score += 0.1
            
            # Field of study match
            if paper.field_of_study in params.include_fields:
                score += 0.1
            
            # Year recency
            year_factor = (paper.year - params.years[0]) / (params.years[1] - params.years[0])
            score += 0.1 * year_factor
            
            return min(score, 1.0)
        
        # Calculate relevance scores
        for paper in papers:
            paper.relevance_score = calculate_relevance(paper)
            paper.retrieved_at = datetime.now()
        
        # Filter by relevance and citations
        filtered_papers = [
            p for p in papers 
            if p.relevance_score >= 0.3 
            and p.citations >= params.min_citations
            and p.year >= params.years[0]
            and p.year <= params.years[1]
            and p.paper_type in params.paper_types
            and not any(exclude in p.title or exclude in p.abstract 
                       for exclude in params.exclude_topics)
        ]
        
        # Sort by relevance score descending
        filtered_papers.sort(key=lambda x: x.relevance_score, reverse=True)
        
        logger.info(f"Filtered to {len(filtered_papers)} papers based on relevance")
        return filtered_papers[:params.max_results]
    
    def assess_source_quality(self, papers: List[AcademicPaper]) -> List[AcademicPaper]:
        """Assess and assign quality scores to papers."""
        
        for paper in papers:
            quality_score = 0
            
            # Citation count
            if paper.citations >= 1000:
                quality_score += 3
            elif paper.citations >= 500:
                quality_score += 2.5
            elif paper.citations >= 100:
                quality_score += 2
            elif paper.citations >= 50:
                quality_score += 1
            elif paper.citations >= 10:
                quality_score += 0.5
            
            # Journal quality (based on known reputation)
            high_quality_journals = [
                "American Economic Review",
                "Journal of Political Economy",
                "Quarterly Journal of Economics",
                "Econometrica",
                "Review of Economic Studies",
                "Journal of International Economics"
            ]
            
            if paper.journal in high_quality_journals:
                quality_score += 3
            elif paper.journal and "international" in paper.journal.lower():
                quality_score += 1.5
            
            # Paper type
            if paper.paper_type == PaperType.JOURNAL_ARTICLE:
                quality_score += 1
            elif paper.paper_type == PaperType.WORKING_PAPER:
                quality_score += 0.5
            
            # DOI presence
            if paper.doi:
                quality_score += 0.5
            
            # Assign quality enum
            if quality_score >= 5:
                paper.quality_score = SourceQuality.HIGH
            elif quality_score >= 3.5:
                paper.quality_score = SourceQuality.MEDIUM_HIGH
            elif quality_score >= 2:
                paper.quality_score = SourceQuality.MEDIUM
            else:
                paper.quality_score = SourceQuality.LOW
        
        logger.info("Quality assessment complete")
        return papers
    
    def fetch_and_filter_literature(self, search_params: SearchParameters) -> List[AcademicPaper]:
        """Complete process: fetch, filter, and assess literature."""
        
        logger.info("=== Starting literature search and filtering ===")
        
        # Step 1: Fetch candidate papers
        raw_papers = self.search_google_scholar(search_params)
        
        if not raw_papers:
            logger.warning("No papers found")
            return []
        
        # Step 2: Filter by relevance
        relevant_papers = self.filter_by_relevance(raw_papers, search_params)
        
        if not relevant_papers:
            logger.warning("No papers passed relevance filter")
            return []
        
        # Step 3: Assess quality
        final_papers = self.assess_source_quality(relevant_papers)
        
        # Store results
        for paper in final_papers:
            paper_id = paper.doi or paper.title.replace(" ", "_").lower()
            self.papers[paper_id] = paper
        
        logger.info(f"=== Literature search complete. {len(final_papers)} papers retained ===")
        
        return final_papers
    
    def save_literature_results(self, papers: List[AcademicPaper], 
                               filename: Optional[str] = None) -> str:
        """Save literature results to JSON file."""
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"literature_search_{timestamp}.json"
        
        save_path = self.output_dir / filename
        
        data = {
            'search_timestamp': datetime.now().isoformat(),
            'total_papers': len(papers),
            'papers': [p.to_dict() for p in papers],
            'statistics': {
                'by_quality': {
                    'high': sum(1 for p in papers if p.quality_score == SourceQuality.HIGH),
                    'medium_high': sum(1 for p in papers if p.quality_score == SourceQuality.MEDIUM_HIGH),
                    'medium': sum(1 for p in papers if p.quality_score == SourceQuality.MEDIUM),
                    'low': sum(1 for p in papers if p.quality_score == SourceQuality.LOW)
                },
                'by_type': {
                    pt.value: sum(1 for p in papers if p.paper_type == pt)
                    for pt in PaperType
                },
                'average_citations': sum(p.citations for p in papers) / len(papers) if papers else 0,
                'average_relevance': sum(p.relevance_score for p in papers) / len(papers) if papers else 0
            }
        }
        
        with open(save_path, 'w') as f:
            json.dump(data, f, indent=2)
        
        logger.info(f"Results saved to {save_path}")
        return str(save_path)
    
    def update_literature_matrix(self, papers: List[AcademicPaper]) -> None:
        """Update the literature review matrix markdown file."""
        
        matrix_path = Path("02-literature-review/literature_matrix.md")
        
        # If matrix exists, append to it; otherwise create new
        if matrix_path.exists():
            with open(matrix_path, 'r') as f:
                existing_content = f.read()
        else:
            existing_content = """# Literature Matrix

## Purpose
Tracks all sources reviewed for the literature review.

---

## Matrix

| Citation | Key Argument | Method | Data | Findings | Relevance | Notes |
|----------|--------------|--------|------|----------|-----------|-------|
| Author (Year) | Main thesis | Approach | Dataset | Results | High/Med/Low | Quotes, page #s |
"""
        
        # Append new papers
        with open(matrix_path, 'w') as f:
            f.write(existing_content)
            
            for paper in papers:
                authors_str = ", ".join(paper.authors[:2])
                if len(paper.authors) > 2:
                    authors_str += " et al."
                
                citation = f"{authors_str} ({paper.year})"
                
                f.write(f"\n| {citation} | "
                       f"{paper.title[:50]}... | "
                       f"{paper.paper_type.value} | "
                       f"See abstract | "
                       f"{paper.citations} citations | "
                       f"{'High' if paper.quality_score.value >=3 else 'Medium' if paper.quality_score.value >=2 else 'Low'} | "
                       f"Relevance: {paper.relevance_score:.2f} |")
        
        logger.info(f"Literature matrix updated at {matrix_path}")


def main():
    """Example usage of LiteratureReviewFetcher."""
    print("=== International Economics Literature Search ===")
    
    # Initialize fetcher
    fetcher = LiteratureReviewFetcher()
    
    # Set up search parameters
    search_params = SearchParameters(
        query="RCEP trade agreement gravity model bilateral trade",
        keywords=["RCEP", "gravity model", "trade agreement"],
        years=(2000, 2026),
        max_results=30,
        min_citations=10,
        include_fields=["international_economics", "trade"]
    )
    
    # Execute search
    print("\nSearching and filtering literature...")
    papers = fetcher.fetch_and_filter_literature(search_params)
    
    # Display results summary
    print(f"\n=== Found {len(papers)} Relevant Papers ===")
    
    for i, paper in enumerate(papers[:5], 1):
        print(f"\n{i}. {paper.title}")
        print(f"   Authors: {', '.join(paper.authors[:2])}")
        print(f"   Year: {paper.year} | Citations: {paper.citations}")
        print(f"   Relevance: {paper.relevance_score:.2f} | Quality: {paper.quality_score.name}")
    
    # Save results
    saved_file = fetcher.save_literature_results(papers)
    print(f"\nResults saved to: {saved_file}")
    
    # Update literature matrix
    fetcher.update_literature_matrix(papers)
    
    # Statistics
    quality_counts = {
        q: sum(1 for p in papers if p.quality_score == q)
        for q in SourceQuality
    }
    
    print(f"\n=== Quality Summary ===")
    for quality, count in quality_counts.items():
        if count > 0:
            print(f"  {quality.name}: {count} papers")
    
    avg_citations = sum(p.citations for p in papers) / len(papers) if papers else 0
    avg_relevance = sum(p.relevance_score for p in papers) / len(papers) if papers else 0
    
    print(f"\nAverage citations: {avg_citations:.1f}")
    print(f"Average relevance score: {avg_relevance:.3f}")
    print(f"\nCheck log file for detailed info: literature_fetcher.log")


if __name__ == "__main__":
    main()
