"""
TSV Data Loader
Loads TSV files and converts them to the standard format
"""

import csv
import json
from typing import List, Dict, Any


def load_tsv_file(tsv_path: str, limit: int = None) -> List[Dict[str, Any]]:
    """
    Load TSV file and convert to list of dictionaries
    
    Args:
        tsv_path: Path to TSV file
        limit: Maximum number of items to load
    
    Returns:
        List of dictionaries
    """
    data = []
    
    with open(tsv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter='\t')
        
        for i, row in enumerate(reader):
            if limit and i >= limit:
                break
            
            data.append(row)
    
    return data


def convert_tsv_to_json(tsv_path: str, json_path: str, limit: int = None):
    """
    Convert TSV file to JSON format
    
    Args:
        tsv_path: Path to input TSV file
        json_path: Path to output JSON file
        limit: Maximum number of items to convert
    """
    data = load_tsv_file(tsv_path, limit)
    
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Converted {len(data)} items from TSV to JSON")
    print(f"Output: {json_path}")
