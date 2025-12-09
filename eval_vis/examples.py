#!/usr/bin/env python
"""
Examples of using the QA Visualization System
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from eval_vis.data_loader import DataLoader
from eval_vis.format_adapter import GenericAdapter, register_format
from eval_vis.statistics import StatisticsCalculator


def example_1_basic_loading():
    """Example 1: Basic data loading and statistics"""
    print("\n" + "="*60)
    print("Example 1: Basic Data Loading and Statistics")
    print("="*60)
    
    # Load SITE-Bench format data
    loader = DataLoader(format_name='site_bench')
    
    json_path = '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json'
    
    if loader.load_json(json_path, limit=100):
        print("\n✓ Data loaded successfully!")
        print(f"Total items: {loader.get_total_items()}")
        print(f"Categories: {loader.get_categories()}")
        print(f"Datasets: {loader.get_datasets()}")
        
        # Print statistics
        print(loader.get_statistics_summary())
    else:
        print("✗ Failed to load data")


def example_2_filtering():
    """Example 2: Filtering data by category and dataset"""
    print("\n" + "="*60)
    print("Example 2: Filtering Data")
    print("="*60)
    
    loader = DataLoader(format_name='site_bench')
    json_path = '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json'
    
    if loader.load_json(json_path, limit=100):
        # Get first category
        categories = loader.get_categories()
        if categories:
            category = categories[0]
            items = loader.get_items_by_category(category)
            print(f"\n✓ Found {len(items)} items in category '{category}'")
            
            if items:
                item = items[0]
                print(f"\nFirst item in '{category}':")
                print(f"  Question: {item['question'][:100]}...")
                print(f"  Answer: {item['answer']}")
                print(f"  Dataset: {item['dataset']}")
        
        # Get first dataset
        datasets = loader.get_datasets()
        if datasets:
            dataset = datasets[0]
            items = loader.get_items_by_dataset(dataset)
            print(f"\n✓ Found {len(items)} items in dataset '{dataset}'")


def example_3_custom_format():
    """Example 3: Using custom format adapter"""
    print("\n" + "="*60)
    print("Example 3: Custom Format Adapter")
    print("="*60)
    
    # Create a custom adapter for different field names
    custom_adapter = GenericAdapter(
        question_key='q',
        options_key='choices',
        answer_key='correct_answer',
        category_key='type',
        dataset_key='source',
        visual_key='images'
    )
    
    register_format(custom_adapter)
    print("✓ Custom format adapter registered as 'generic'")
    
    # Example of how to use it
    print("\nExample JSON structure for custom format:")
    print("""
    {
        "q": "What is this?",
        "choices": ["<image>", "<image>"],
        "correct_answer": "A",
        "type": "object_recognition",
        "source": "custom_dataset",
        "images": ["path/to/img1.jpg", "path/to/img2.jpg"]
    }
    """)


def example_4_statistics():
    """Example 4: Detailed statistics"""
    print("\n" + "="*60)
    print("Example 4: Detailed Statistics")
    print("="*60)
    
    loader = DataLoader(format_name='site_bench')
    json_path = '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json'
    
    if loader.load_json(json_path, limit=100):
        stats = loader.get_statistics()
        
        print("\n✓ Statistics computed:")
        print(f"\nTotal items: {stats['total_items']}")
        
        print("\nCategory Statistics:")
        for cat, cat_stats in stats['category_stats'].items():
            print(f"  {cat}: {cat_stats['count']} items ({cat_stats['percentage']:.1f}%)")
        
        print("\nDataset Statistics:")
        for ds, ds_stats in stats['dataset_stats'].items():
            print(f"  {ds}: {ds_stats['count']} items ({ds_stats['percentage']:.1f}%)")
        
        print("\nQuestion Length Statistics:")
        ql = stats['question_length']
        print(f"  Min: {ql.get('min', 'N/A')}")
        print(f"  Max: {ql.get('max', 'N/A')}")
        print(f"  Mean: {ql.get('mean', 'N/A'):.2f}")
        print(f"  Median: {ql.get('median', 'N/A')}")
        
        print("\nAnswer Distribution:")
        for ans, count in stats['answer_distribution'].items():
            print(f"  {ans}: {count}")
        
        print("\nOptions Distribution:")
        for num_opts, count in stats['options_distribution'].items():
            print(f"  {num_opts} options: {count} items")


def example_5_item_access():
    """Example 5: Accessing individual items"""
    print("\n" + "="*60)
    print("Example 5: Accessing Individual Items")
    print("="*60)
    
    loader = DataLoader(format_name='site_bench')
    json_path = '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json'
    
    if loader.load_json(json_path, limit=10):
        # Get first item
        item = loader.get_item(0)
        if item:
            print("\n✓ First item details:")
            print(f"  Question: {item['question']}")
            print(f"  Options: {len(item['options'])} options")
            print(f"  Answer: {item['answer']}")
            print(f"  Category: {item['category']}")
            print(f"  Dataset: {item['dataset']}")
            print(f"  Images: {len(item['visual'])} images")
            print(f"  Image paths: {item['visual']}")


def main():
    """Run all examples"""
    print("\n" + "="*60)
    print("QA Visualization System - Examples")
    print("="*60)
    
    try:
        example_1_basic_loading()
        example_2_filtering()
        example_3_custom_format()
        example_4_statistics()
        example_5_item_access()
        
        print("\n" + "="*60)
        print("✓ All examples completed successfully!")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
