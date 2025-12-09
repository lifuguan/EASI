#!/usr/bin/env python
"""
Test script for QA Visualization System
"""

import sys
import time
import requests
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from eval_vis.data_loader import DataLoader


def test_data_loader():
    """Test data loader functionality"""
    print("\n" + "="*60)
    print("Testing Data Loader")
    print("="*60)
    
    loader = DataLoader(format_name='site_bench')
    json_path = '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json'
    
    print(f"\nLoading data from: {json_path}")
    success = loader.load_json(json_path, limit=50)
    
    if success:
        print("✓ Data loaded successfully")
        print(f"  Total items: {loader.get_total_items()}")
        print(f"  Categories: {len(loader.get_categories())}")
        print(f"  Datasets: {len(loader.get_datasets())}")
        
        # Test filtering
        categories = loader.get_categories()
        if categories:
            cat = categories[0]
            items = loader.get_items_by_category(cat)
            print(f"  Items in '{cat}': {len(items)}")
        
        # Test statistics
        stats = loader.get_statistics()
        print(f"  Statistics computed: {len(stats)} keys")
        
        return True
    else:
        print("✗ Failed to load data")
        return False


def test_web_api():
    """Test web API endpoints"""
    print("\n" + "="*60)
    print("Testing Web API")
    print("="*60)
    
    base_url = "http://localhost:5000"
    
    # Wait for server to start
    print("\nWaiting for server to start...")
    for i in range(30):
        try:
            response = requests.get(f"{base_url}/api/formats", timeout=2)
            if response.status_code == 200:
                print("✓ Server is running")
                break
        except:
            if i < 29:
                time.sleep(1)
            else:
                print("✗ Server failed to start")
                return False
    
    # Test load endpoint
    print("\nTesting /api/load endpoint...")
    try:
        response = requests.post(f"{base_url}/api/load", json={
            "json_path": "/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json",
            "format": "site_bench",
            "limit": 50
        }, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ Data loaded: {data['total_items']} items")
                print(f"  Categories: {len(data['categories'])}")
                print(f"  Datasets: {len(data['datasets'])}")
            else:
                print(f"✗ Load failed: {data.get('error')}")
                return False
        else:
            print(f"✗ HTTP error: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    # Test statistics endpoint
    print("\nTesting /api/statistics endpoint...")
    try:
        response = requests.get(f"{base_url}/api/statistics", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                stats = data['statistics']
                print(f"✓ Statistics retrieved")
                print(f"  Total items: {stats['total_items']}")
                print(f"  Categories: {stats['categories']['count']}")
            else:
                print(f"✗ Failed to get statistics")
                return False
        else:
            print(f"✗ HTTP error: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    # Test items endpoint
    print("\nTesting /api/items endpoint...")
    try:
        response = requests.get(f"{base_url}/api/items?limit=10", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ Items retrieved: {len(data['items'])} items")
                print(f"  Total available: {data['total']}")
            else:
                print(f"✗ Failed to get items")
                return False
        else:
            print(f"✗ HTTP error: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    # Test item detail endpoint
    print("\nTesting /api/item/<index> endpoint...")
    try:
        response = requests.get(f"{base_url}/api/item/0", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ Item detail retrieved")
                print(f"  Question: {data['question'][:50]}...")
                print(f"  Images: {len(data['images'])}")
                print(f"  Options: {len(data['options'])}")
            else:
                print(f"✗ Failed to get item detail")
                return False
        else:
            print(f"✗ HTTP error: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    # Test search endpoint
    print("\nTesting /api/search endpoint...")
    try:
        response = requests.get(f"{base_url}/api/search?q=image&limit=5", timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ Search completed: {data['count']} results")
            else:
                print(f"✗ Search failed")
                return False
        else:
            print(f"✗ HTTP error: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False
    
    return True


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("QA Visualization System - Test Suite")
    print("="*60)
    
    # Test data loader
    loader_ok = test_data_loader()
    
    # Test web API
    api_ok = test_web_api()
    
    # Summary
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    print(f"Data Loader: {'✓ PASS' if loader_ok else '✗ FAIL'}")
    print(f"Web API: {'✓ PASS' if api_ok else '✗ FAIL'}")
    
    if loader_ok and api_ok:
        print("\n✓ All tests passed!")
        print("\nWeb interface available at: http://localhost:5000")
    else:
        print("\n✗ Some tests failed")
    
    print("="*60 + "\n")


if __name__ == '__main__':
    main()
