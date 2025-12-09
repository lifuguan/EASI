"""
Image Loader for handling different image sources
Supports local files, zip archives, and remote URLs
"""

import os
import io
from typing import Optional, Tuple
from pathlib import Path
import zipfile
from PIL import Image


class ImageLoader:
    """Load images from various sources"""
    
    def __init__(self, base_path: str = ''):
        """
        Initialize image loader
        
        Args:
            base_path: Base path for resolving relative paths
        """
        self.base_path = base_path
        self.zip_cache = {}  # Cache for opened zip files
    
    def load_image(self, image_path: str, max_size: int = 800) -> Optional[Tuple[Image.Image, str]]:
        """
        Load image from various sources
        
        Args:
            image_path: Path to image (relative or absolute)
            max_size: Maximum size for resizing
        
        Returns:
            Tuple of (PIL Image, source_type) or None if failed
        """
        # Try different loading strategies
        strategies = [
            self._load_from_absolute_path,
            self._load_from_relative_path,
            self._load_from_zip,
        ]
        
        for strategy in strategies:
            result = strategy(image_path, max_size)
            if result:
                return result
        
        # Log warning if image not found
        print(f"Warning: Image not found in any source: {image_path}")
        print(f"  Base path: {self.base_path}")
        print(f"  Searched in: absolute path, relative path, zip files")
        
        return None
    
    def _load_from_absolute_path(self, image_path: str, max_size: int) -> Optional[Tuple[Image.Image, str]]:
        """Try loading from absolute path"""
        if os.path.isabs(image_path) and os.path.exists(image_path):
            try:
                img = Image.open(image_path)
                img = self._process_image(img, max_size)
                return img, 'absolute_path'
            except Exception as e:
                print(f"Error loading from absolute path {image_path}: {e}")
        
        return None
    
    def _load_from_relative_path(self, image_path: str, max_size: int) -> Optional[Tuple[Image.Image, str]]:
        """Try loading from relative path with base_path"""
        if self.base_path:
            full_path = os.path.join(self.base_path, image_path)
            if os.path.exists(full_path):
                try:
                    img = Image.open(full_path)
                    img = self._process_image(img, max_size)
                    return img, 'relative_path'
                except Exception as e:
                    print(f"Error loading from relative path {full_path}: {e}")
        
        return None
    
    def _load_from_zip(self, image_path: str, max_size: int) -> Optional[Tuple[Image.Image, str]]:
        """Try loading from zip archive"""
        # Look for zip files in base_path or parent directories
        search_paths = []
        
        if self.base_path:
            search_paths.append(self.base_path)
            search_paths.append(os.path.dirname(self.base_path))
        
        # Also search in common locations
        search_paths.extend([
            '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb',
            os.path.expanduser('~/.cache/huggingface/hub'),
        ])
        
        # Collect all zip files first
        zip_files = []
        for search_path in search_paths:
            if not os.path.exists(search_path):
                continue
            
            # Find zip files
            for root, dirs, files in os.walk(search_path):
                for file in files:
                    if file.endswith('.zip'):
                        zip_path = os.path.join(root, file)
                        if zip_path not in zip_files:
                            zip_files.append(zip_path)
        
        # Try to load from each zip file
        # Sort by filename to ensure consistent order
        for zip_path in sorted(zip_files):
            result = self._try_load_from_zip_file(zip_path, image_path, max_size)
            if result:
                return result
        
        return None
    
    def _try_load_from_zip_file(self, zip_path: str, image_path: str, max_size: int) -> Optional[Tuple[Image.Image, str]]:
        """Try loading image from a specific zip file"""
        try:
            # Use cache to avoid reopening zip files
            if zip_path not in self.zip_cache:
                self.zip_cache[zip_path] = zipfile.ZipFile(zip_path, 'r')
            
            zf = self.zip_cache[zip_path]
            
            # Try different path variations
            path_variations = [
                image_path,
                image_path.lstrip('/'),
                f'data/{image_path}',
                f'data/{image_path.lstrip("/")}',
            ]
            
            for path_var in path_variations:
                try:
                    with zf.open(path_var) as f:
                        img = Image.open(io.BytesIO(f.read()))
                        img = self._process_image(img, max_size)
                        return img, f'zip:{zip_path}'
                except KeyError:
                    continue
            
            return None
        
        except Exception as e:
            print(f"Error loading from zip {zip_path}: {e}")
            return None
    
    @staticmethod
    def _process_image(img: Image.Image, max_size: int) -> Image.Image:
        """Process image: resize and convert to RGB"""
        # Resize if too large
        img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        return img
    
    def close(self):
        """Close all cached zip files"""
        for zf in self.zip_cache.values():
            try:
                zf.close()
            except:
                pass
        self.zip_cache.clear()
    
    def __del__(self):
        """Cleanup on deletion"""
        self.close()
