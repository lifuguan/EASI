#!/usr/bin/env python
"""
Test image loading functionality
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from eval_vis.image_loader import ImageLoader


def test_image_loading():
    """Test image loading from various sources"""
    print("\n" + "="*60)
    print("Testing Image Loading")
    print("="*60)
    
    # Initialize image loader with SITE-Bench dataset path
    base_path = '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb'
    
    loader = ImageLoader(base_path=base_path)
    
    # Test image paths from the dataset
    test_images = [
        'data/SPEC/relative_size/00001793/0.jpg',
        'data/SPEC/absolute_size/00011523/0.jpg',
        'data/SPEC/absolute_size/00019055/0.jpg',
    ]
    
    print(f"\nBase path: {base_path}")
    print(f"Testing {len(test_images)} image paths...\n")
    
    success_count = 0
    for img_path in test_images:
        print(f"Loading: {img_path}")
        result = loader.load_image(img_path)
        
        if result:
            img, source = result
            print(f"  ✓ Success!")
            print(f"    Source: {source}")
            print(f"    Size: {img.size}")
            print(f"    Mode: {img.mode}")
            success_count += 1
        else:
            print(f"  ✗ Failed to load")
        print()
    
    print("="*60)
    print(f"Results: {success_count}/{len(test_images)} images loaded successfully")
    print("="*60 + "\n")
    
    return success_count == len(test_images)


if __name__ == '__main__':
    success = test_image_loading()
    sys.exit(0 if success else 1)
