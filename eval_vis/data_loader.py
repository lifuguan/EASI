"""
Data Loader for QA datasets
Handles loading and parsing JSON files
"""

import json
import os
from typing import List, Dict, Any, Optional
from pathlib import Path
from .format_adapter import get_adapter, SITEBenchAdapter
from .statistics import StatisticsCalculator


class DataLoader:
    """Load and parse QA dataset JSON files"""
    
    def __init__(self, format_name: str = 'site_bench', base_path: str = ''):
        """
        Initialize data loader
        
        Args:
            format_name: Format adapter name
            base_path: Base path for resolving relative image paths
        """
        self.adapter = get_adapter(format_name)
        if not self.adapter:
            self.adapter = SITEBenchAdapter()
        
        self.base_path = base_path
        self.data = []
        self.statistics = StatisticsCalculator()
    
    def load_json(self, json_path: str, limit: Optional[int] = None) -> bool:
        """
        Load JSON file
        
        Args:
            json_path: Path to JSON file
            limit: Maximum number of items to load (None for all)
        
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                raw_data = json.load(f)
            
            if not isinstance(raw_data, list):
                print(f"Error: JSON root must be a list, got {type(raw_data)}")
                return False
            
            self.data = []
            count = 0
            
            for item in raw_data:
                if not self.adapter.validate_item(item):
                    print(f"Warning: Item {count} failed validation, skipping")
                    continue
                
                parsed_item = self.adapter.parse_item(item)
                self.data.append(parsed_item)
                self.statistics.add_item(parsed_item)
                
                count += 1
                if limit and count >= limit:
                    break
            
            print(f"Loaded {len(self.data)} items from {json_path}")
            return True
        
        except Exception as e:
            print(f"Error loading JSON: {e}")
            return False
    
    def get_item(self, index: int) -> Optional[Dict[str, Any]]:
        """Get item by index"""
        if 0 <= index < len(self.data):
            return self.data[index]
        return None
    
    def get_items_by_category(self, category: str) -> List[Dict[str, Any]]:
        """Get all items in a category"""
        return [item for item in self.data if item.get('category') == category]
    
    def get_items_by_dataset(self, dataset: str) -> List[Dict[str, Any]]:
        """Get all items from a dataset"""
        return [item for item in self.data if item.get('dataset') == dataset]
    
    def filter_items(self, 
                    category: Optional[str] = None,
                    dataset: Optional[str] = None,
                    limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Filter items by category and/or dataset
        
        Args:
            category: Filter by category
            dataset: Filter by dataset
            limit: Maximum number of items to return
        
        Returns:
            Filtered list of items
        """
        result = self.data
        
        if category:
            result = [item for item in result if item.get('category') == category]
        
        if dataset:
            result = [item for item in result if item.get('dataset') == dataset]
        
        if limit:
            result = result[:limit]
        
        return result
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get computed statistics"""
        return self.statistics.compute_statistics()
    
    def get_statistics_summary(self) -> str:
        """Get statistics summary"""
        return self.statistics.get_summary()
    
    def resolve_image_path(self, relative_path: str) -> str:
        """Resolve image path"""
        if os.path.isabs(relative_path):
            return relative_path
        
        if self.base_path:
            return os.path.join(self.base_path, relative_path)
        
        return relative_path
    
    def get_total_items(self) -> int:
        """Get total number of items"""
        return len(self.data)
    
    def get_categories(self) -> List[str]:
        """Get list of all categories"""
        return list(self.statistics.categories.keys())
    
    def get_datasets(self) -> List[str]:
        """Get list of all datasets"""
        return list(self.statistics.datasets.keys())
