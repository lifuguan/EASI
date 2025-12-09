"""
QA Visualization Module for VLM Evaluation
"""

from .format_adapter import FormatAdapter, register_format, get_adapter, list_formats
from .statistics import StatisticsCalculator
from .data_loader import DataLoader
from .image_loader import ImageLoader

# Import TSV modules if available
try:
    from .tsv_adapter import TSVAdapter
    from .tsv_loader import load_tsv_file, convert_tsv_to_json
    _tsv_available = True
except ImportError:
    _tsv_available = False

from .app import app

__all__ = [
    'FormatAdapter',
    'register_format',
    'get_adapter',
    'list_formats',
    'StatisticsCalculator',
    'DataLoader',
    'ImageLoader',
    'app',
]

if _tsv_available:
    __all__.extend(['TSVAdapter', 'load_tsv_file', 'convert_tsv_to_json'])
