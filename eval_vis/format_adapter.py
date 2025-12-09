"""
Format Adapter for handling different JSON annotation formats
Provides extensible interface for different dataset formats
"""

from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional
import json


class FormatAdapter(ABC):
    """Base class for format adapters"""
    
    format_name: str = "base"
    
    @abstractmethod
    def parse_item(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse a single item from the dataset
        
        Returns:
            {
                'question': str,
                'options': List[str],
                'answer': str,
                'category': str,
                'dataset': str,
                'visual': List[str],  # image paths
                'metadata': Dict[str, Any]  # additional metadata
            }
        """
        pass
    
    @abstractmethod
    def validate_item(self, item: Dict[str, Any]) -> bool:
        """Validate if item has required fields"""
        pass


class SITEBenchAdapter(FormatAdapter):
    """Adapter for SITE-Bench format (image_test.json)"""
    
    format_name = "site_bench"
    
    def parse_item(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """Parse SITE-Bench format item"""
        return {
            'question': item.get('question', ''),
            'options': item.get('options', []),
            'answer': item.get('answer', ''),
            'category': item.get('category', 'unknown'),
            'dataset': item.get('dataset', 'unknown'),
            'visual': item.get('visual', []),
            'metadata': {
                'original_format': 'site_bench',
                'num_options': len(item.get('options', [])),
            }
        }
    
    def validate_item(self, item: Dict[str, Any]) -> bool:
        """Validate SITE-Bench format"""
        required_fields = ['question', 'options', 'answer', 'category', 'dataset', 'visual']
        return all(field in item for field in required_fields)


class GenericAdapter(FormatAdapter):
    """Generic adapter for flexible JSON formats"""
    
    format_name = "generic"
    
    def __init__(self, 
                 question_key: str = 'question',
                 options_key: str = 'options',
                 answer_key: str = 'answer',
                 category_key: str = 'category',
                 dataset_key: str = 'dataset',
                 visual_key: str = 'visual'):
        """
        Initialize generic adapter with custom field mappings
        
        Args:
            question_key: Key for question field
            options_key: Key for options field
            answer_key: Key for answer field
            category_key: Key for category field
            dataset_key: Key for dataset field
            visual_key: Key for visual/image paths field
        """
        self.question_key = question_key
        self.options_key = options_key
        self.answer_key = answer_key
        self.category_key = category_key
        self.dataset_key = dataset_key
        self.visual_key = visual_key
    
    def parse_item(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """Parse item with custom field mappings"""
        # Handle options - could be list or dict
        options = item.get(self.options_key, [])
        if isinstance(options, dict):
            options = list(options.values())
        
        return {
            'question': item.get(self.question_key, ''),
            'options': options,
            'answer': item.get(self.answer_key, ''),
            'category': item.get(self.category_key, 'unknown'),
            'dataset': item.get(self.dataset_key, 'unknown'),
            'visual': item.get(self.visual_key, []),
            'metadata': {
                'original_format': 'generic',
                'num_options': len(options),
            }
        }
    
    def validate_item(self, item: Dict[str, Any]) -> bool:
        """Validate item has required fields"""
        required_fields = [self.question_key, self.options_key, self.answer_key, 
                          self.category_key, self.dataset_key, self.visual_key]
        return all(field in item for field in required_fields)


# Global registry for format adapters
_FORMAT_REGISTRY: Dict[str, FormatAdapter] = {}


def register_format(adapter: FormatAdapter) -> None:
    """Register a format adapter"""
    _FORMAT_REGISTRY[adapter.format_name] = adapter


def get_adapter(format_name: str) -> Optional[FormatAdapter]:
    """Get adapter by format name"""
    return _FORMAT_REGISTRY.get(format_name)


def list_formats() -> List[str]:
    """List all registered formats"""
    return list(_FORMAT_REGISTRY.keys())


# Import TSV adapter
try:
    from .tsv_adapter import TSVAdapter
    _tsv_available = True
except ImportError:
    _tsv_available = False

# Register default adapters
register_format(SITEBenchAdapter())
if _tsv_available:
    register_format(TSVAdapter())
