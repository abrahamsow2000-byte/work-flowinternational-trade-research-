#!/usr/bin/env python3
"""
Data Availability Checker for International Economics Research
Verifies if required research details and data sources are accessible before
initiating data retrieval process.
"""

import logging
import os
from typing import Dict, List, Tuple, Any, Optional
from dataclasses import dataclass, field
from pathlib import Path
import json
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('data_checker.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class DataSourceRequirement:
    """Represents a data source requirement for research."""
    name: str
    url: str
    variables: List[str]
    required: bool = True
    access_method: str = "api"
    priority: int = 1
    check_attempts: int = 0
    status: str = "pending"
    last_checked: Optional[datetime] = None
    notes: str = ""

@dataclass
class ResearchRequirements:
    """Complete research requirements specification."""
    topic: str
    research_question: str
    data_sources: List[DataSourceRequirement] = field(default_factory=list)
    required_files: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    last_updated: datetime = field(default_factory=datetime.now)

class DataAvailabilityChecker:
    """Main class for checking data availability and research completeness."""
    
    def __init__(self, requirements_file: Optional[str] = None):
        self.requirements: Optional[ResearchRequirements] = None
        self.requirements_file = requirements_file
        self.check_results: Dict[str, Any] = {}
        
        if requirements_file and Path(requirements_file).exists():
            self.load_requirements(requirements_file)
        
        # Create necessary directories
        self.log_dir = Path("logs")
        self.log_dir.mkdir(exist_ok=True)
        
        self.results_dir = Path("results")
        self.results_dir.mkdir(exist_ok=True)
    
    def load_requirements(self, filepath: str) -> None:
        """Load research requirements from a JSON file."""
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            self.requirements = ResearchRequirements(
                topic=data.get('topic', ''),
                research_question=data.get('research_question', ''),
                required_files=data.get('required_files', [])
            )
            
            # Load data sources
            for source_data in data.get('data_sources', []):
                self.requirements.data_sources.append(
                    DataSourceRequirement(**source_data)
                )
            
            logger.info(f"Successfully loaded requirements from {filepath}")
            
        except Exception as e:
            logger.error(f"Error loading requirements: {str(e)}")
            raise
    
    def save_requirements(self, filepath: Optional[str] = None) -> None:
        """Save research requirements to a JSON file."""
        if not self.requirements:
            raise ValueError("No requirements to save")
        
        save_path = Path(filepath or self.requirements_file or "research_requirements.json")
        
        # Convert to JSON-serializable format
        data = {
            'topic': self.requirements.topic,
            'research_question': self.requirements.research_question,
            'required_files': self.requirements.required_files,
            'data_sources': [
                {
                    'name': src.name,
                    'url': src.url,
                    'variables': src.variables,
                    'required': src.required,
                    'access_method': src.access_method,
                    'priority': src.priority,
                    'check_attempts': src.check_attempts,
                    'status': src.status,
                    'last_checked': src.last_checked.isoformat() if src.last_checked else None,
                    'notes': src.notes
                }
                for src in self.requirements.data_sources
            ],
            'created_at': self.requirements.created_at.isoformat(),
            'last_updated': datetime.now().isoformat()
        }
        
        with open(save_path, 'w') as f:
            json.dump(data, f, indent=2)
        
        logger.info(f"Requirements saved to {save_path}")
    
    def check_file_availability(self, base_path: str = ".") -> Dict[str, bool]:
        """Check if all required research files exist."""
        if not self.requirements:
            raise ValueError("No requirements loaded")
        
        results = {}
        
        for filepath in self.requirements.required_files:
            full_path = Path(base_path) / filepath
            exists = full_path.exists()
            results[str(filepath)] = exists
            
            if exists:
                logger.info(f"Found required file: {filepath}")
            else:
                logger.warning(f"Missing required file: {filepath}")
        
        self.check_results['file_availability'] = results
        return results
    
    def check_data_source(self, source: DataSourceRequirement) -> Tuple[bool, str]:
        """
        Check availability of a single data source.
        
        Returns: (is_available, status_message)
        """
        import requests
        
        source.check_attempts += 1
        source.last_checked = datetime.now()
        
        try:
            # For API sources, test with a simple request
            if source.access_method == "api":
                response = requests.get(source.url, timeout=10)
                if response.status_code == 200:
                    source.status = "available"
                    return True, "Accessible (200 OK)"
                elif response.status_code == 404:
                    source.status = "not_found"
                    return False, "Not Found (404)"
                elif response.status_code == 403:
                    source.status = "forbidden"
                    return False, "Access Forbidden (403)"
                else:
                    source.status = f"error_{response.status_code}"
                    return False, f"Error: HTTP {response.status_code}"
            
            # For download sources, check URL reachability
            elif source.access_method == "download":
                response = requests.head(source.url, timeout=10, allow_redirects=True)
                if response.status_code in [200, 301, 302]:
                    source.status = "available"
                    return True, "File available for download"
                else:
                    source.status = f"error_{response.status_code}"
                    return False, f"File not accessible (HTTP {response.status_code})"
            
            # Manual sources require user confirmation
            elif source.access_method == "manual":
                source.status = "needs_verification"
                return False, "Manual source requires verification"
            
            else:
                source.status = "unknown_method"
                return False, f"Unknown access method: {source.access_method}"
                
        except requests.exceptions.RequestException as e:
            source.status = "connection_error"
            return False, f"Connection error: {str(e)}"
        except Exception as e:
            source.status = "unknown_error"
            return False, f"Unexpected error: {str(e)}"
    
    def check_all_data_sources(self) -> Dict[str, Any]:
        """Check availability of all data sources."""
        if not self.requirements:
            raise ValueError("No requirements loaded")
        
        results = {
            'summary': {
                'total': len(self.requirements.data_sources),
                'available': 0,
                'unavailable': 0,
                'needs_verification': 0
            },
            'sources': {}
        }
        
        for source in self.requirements.data_sources:
            is_available, status_msg = self.check_data_source(source)
            results['sources'][source.name] = {
                'is_available': is_available,
                'status': source.status,
                'message': status_msg,
                'priority': source.priority,
                'required': source.required
            }
            
            if is_available:
                results['summary']['available'] += 1
            elif source.status == "needs_verification":
                results['summary']['needs_verification'] += 1
            else:
                results['summary']['unavailable'] += 1
            
            logger.info(f"Checked {source.name}: {status_msg}")
        
        self.check_results['data_sources'] = results
        return results
    
    def validate_research_readiness(self) -> Dict[str, Any]:
        """
        Run complete validation of research readiness.
        
        Returns comprehensive validation report.
        """
        logger.info("=== Starting research readiness validation ===")
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'research_topic': self.requirements.topic if self.requirements else None,
            'components': {}
        }
        
        # Check research requirements basics
        if not self.requirements:
            report['components']['requirements'] = {'status': 'missing'}
            logger.error("No research requirements loaded")
        else:
            requirements_ok = bool(
                self.requirements.topic and 
                self.requirements.research_question
            )
            
            report['components']['requirements'] = {
                'status': 'ready' if requirements_ok else 'incomplete',
                'has_topic': bool(self.requirements.topic),
                'has_research_question': bool(self.requirements.research_question),
                'has_data_sources': len(self.requirements.data_sources) > 0
            }
            
            if requirements_ok:
                logger.info("Research requirements: OK")
            else:
                logger.warning("Research requirements incomplete")
        
        # Check file availability
        if self.requirements and self.requirements.required_files:
            file_results = self.check_file_availability()
            all_files_present = all(file_results.values())
            report['components']['files'] = {
                'status': 'ready' if all_files_present else 'missing_files',
                'details': file_results
            }
        
        # Check data sources
        if self.requirements and self.requirements.data_sources:
            data_results = self.check_all_data_sources()
            report['components']['data_sources'] = data_results
        
        # Overall assessment
        overall_ok = (
            report.get('components', {}).get('requirements', {}).get('status') == 'ready' and
            (report.get('components', {}).get('files', {}).get('status') == 'ready' or 
             report.get('components', {}).get('files', {}).get('status') is None) and
            report.get('components', {}).get('data_sources', {}).get('summary', {}).get('available', 0) > 0
        )
        
        report['overall'] = {
            'ready_for_data_collection': overall_ok,
            'critical_issues': 0
        }
        
        # Save report
        report_file = self.results_dir / f"availability_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"=== Validation complete. Report saved to {report_file} ===")
        
        self.check_results = report
        return report
    
    def generate_recovery_plan(self) -> Dict[str, List[str]]:
        """Generate recovery plan based on check results."""
        if not self.check_results:
            return {'error': 'No check results available'}
        
        recovery_plan = {
            'high_priority': [],
            'medium_priority': [],
            'low_priority': [],
            'alternative_sources': []
        }
        
        if self.requirements:
            for source in self.requirements.data_sources:
                if source.status != "available":
                    if source.required and source.priority <= 2:
                        recovery_plan['high_priority'].append(
                            f"Fix {source.name}: {source.notes}"
                        )
                    elif source.required and source.priority <= 3:
                        recovery_plan['medium_priority'].append(
                            f"Verify {source.name}: {source.notes}"
                        )
        
        return recovery_plan


def main():
    """Example usage of DataAvailabilityChecker."""
    print("=== Data Availability Checker for International Economics Research ===")
    
    # Example requirements setup
    requirements = ResearchRequirements(
        topic="RCEP and Bilateral Trade Flows",
        research_question="What is the impact of RCEP on bilateral trade between China and Southeast Asia?",
        required_files=[
            "01-topic-selection/topic_proposal.md",
            "03-methodology/data_sources.md"
        ]
    )
    
    # Add example data sources
    requirements.data_sources.extend([
        DataSourceRequirement(
            name="UN Comtrade",
            url="https://comtrade.un.org/api/refs/da/bulk",
            variables=["bilateral_trade", "commodity_codes"],
            required=True,
            priority=1
        ),
        DataSourceRequirement(
            name="WTO Data",
            url="https://data.wto.org/api",
            variables=["tariff_rates", "agreements"],
            required=True,
            priority=2
        ),
        DataSourceRequirement(
            name="CEPII Gravity",
            url="https://www.cepii.fr/CEPII/fr/bdd_modele/bdd_modele_presentation.asp?id=8",
            variables=["distance", "contiguity"],
            required=True,
            priority=2,
            access_method="download"
        ),
        DataSourceRequirement(
            name="World Bank WDI",
            url="https://api.worldbank.org/v2/country/all/indicator",
            variables=["GDP", "population"],
            required=True,
            priority=1
        )
    ])
    
    # Initialize checker
    checker = DataAvailabilityChecker()
    checker.requirements = requirements
    checker.save_requirements("research_requirements.json")
    
    # Run validation
    print("\nRunning validation...")
    report = checker.validate_research_readiness()
    
    # Print summary
    print("\n=== Validation Summary ===")
    print(f"Research Topic: {report['research_topic']}")
    print(f"Ready for data collection: {'✅ YES' if report['overall']['ready_for_data_collection'] else '❌ NO'}")
    
    if 'data_sources' in report['components']:
        ds_summary = report['components']['data_sources']['summary']
        print(f"\nData sources: {ds_summary['available']} available, "
              f"{ds_summary['unavailable']} unavailable, "
              f"{ds_summary['needs_verification']} need verification")
    
    # Recovery plan
    print("\n=== Recovery Plan ===")
    recovery_plan = checker.generate_recovery_plan()
    
    if recovery_plan['high_priority']:
        print("\nHigh Priority Actions:")
        for action in recovery_plan['high_priority']:
            print(f"  • {action}")
    
    print("\nCheck logs at: data_checker.log")


if __name__ == "__main__":
    main()
