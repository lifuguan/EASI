"""
TSV Format Adapter for EASI-Leaderboard-Data
Handles TSV files with Base64 encoded images
"""

import json
import base64
from io import BytesIO
from PIL import Image
from typing import Dict, Any, Optional
from .format_adapter import FormatAdapter


class TSVAdapter(FormatAdapter):
    """Adapter for TSV format with Base64 images"""
    
    format_name = "tsv_base64"
    
    def parse_item(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """
        Parse TSV item
        
        Expected format:
        {
            'index': int,
            'image': str (Base64 encoded),
            'question': str,
            'answer': str,
            'category': str,
            'A': str,
            'B': str,
            'C': str,
            'D': str,
            'g_index': int
        }
        """
        # Parse image - it's a JSON array with Base64 strings
        images = []
        if 'image' in item and item['image']:
            try:
                # Parse the JSON array
                image_data = json.loads(item['image'])
                if isinstance(image_data, list):
                    images = image_data
                else:
                    images = [image_data]
            except:
                images = [item['image']]
        
        # Parse options
        options = []
        for opt in ['A', 'B', 'C', 'D']:
            if opt in item and item[opt]:
                options.append(item[opt])
        
        return {
            'question': item.get('question', ''),
            'options': options,
            'answer': item.get('answer', ''),
            'category': item.get('category', 'unknown'),
            'dataset': 'EASI',
            'visual': images,  # Base64 encoded images
            'metadata': {
                'index': item.get('index'),
                'g_index': item.get('g_index'),
                'format': 'tsv_base64'
            }
        }
    
    def validate_item(self, item: Dict[str, Any]) -> bool:
        """Validate TSV item"""
        required_fields = ['question', 'answer']
        return all(field in item for field in required_fields)
