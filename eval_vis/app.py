"""
Flask Web Application for QA Visualization
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
import json
from pathlib import Path
from typing import Optional
import base64
from io import BytesIO
from PIL import Image

from .data_loader import DataLoader
from .format_adapter import list_formats
from .image_loader import ImageLoader

app = Flask(__name__, 
            template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
            static_folder=os.path.join(os.path.dirname(__file__), 'static'))
CORS(app)

# Global data loader and image loader
data_loader: Optional[DataLoader] = None
image_loader: Optional[ImageLoader] = None


def load_image_as_base64(image_path: str, max_size: int = 800) -> Optional[str]:
    """Load image and convert to base64"""
    global image_loader
    
    try:
        img = None
        
        # Use ImageLoader to handle various image sources
        if image_loader:
            result = image_loader.load_image(image_path, max_size)
            if result:
                img, source = result
                print(f"Image loaded from {source}: {image_path}")
            else:
                print(f"ImageLoader failed to load: {image_path}")
                return None
        else:
            # Fallback to simple file loading
            print(f"ImageLoader not initialized, trying direct file load: {image_path}")
            if not os.path.exists(image_path):
                return None
            
            img = Image.open(image_path)
            img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
            if img.mode != 'RGB':
                img = img.convert('RGB')
        
        if img is None:
            return None
        
        # Convert to base64
        buffer = BytesIO()
        img.save(buffer, format='JPEG', quality=85)
        buffer.seek(0)
        img_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        return f"data:image/jpeg;base64,{img_base64}"
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        import traceback
        traceback.print_exc()
        return None


@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')


@app.route('/api/load', methods=['POST'])
def load_data():
    """Load JSON data"""
    global data_loader, image_loader
    
    try:
        json_path = request.json.get('json_path')
        format_name = request.json.get('format', 'site_bench')
        base_path = request.json.get('base_path', '')
        limit = request.json.get('limit')
        
        if not json_path or not os.path.exists(json_path):
            return jsonify({'success': False, 'error': 'JSON file not found'}), 400
        
        # Initialize image loader with base path
        # If no base_path provided, use the directory of the JSON file
        if not base_path:
            base_path = os.path.dirname(json_path)
        
        image_loader = ImageLoader(base_path=base_path)
        
        data_loader = DataLoader(format_name=format_name, base_path=base_path)
        success = data_loader.load_json(json_path, limit=limit)
        
        if not success:
            return jsonify({'success': False, 'error': 'Failed to load JSON'}), 400
        
        stats = data_loader.get_statistics()
        
        return jsonify({
            'success': True,
            'total_items': data_loader.get_total_items(),
            'categories': data_loader.get_categories(),
            'datasets': data_loader.get_datasets(),
            'statistics': stats,
        })
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/item/<int:index>')
def get_item(index: int):
    """Get item by index"""
    if not data_loader:
        return jsonify({'success': False, 'error': 'No data loaded'}), 400
    
    item = data_loader.get_item(index)
    if not item:
        return jsonify({'success': False, 'error': 'Item not found'}), 404
    
    # Load images
    images = []
    for img_path in item.get('visual', []):
        # Pass the original image path directly to load_image_as_base64
        # It will use the ImageLoader to find it in zip files or filesystem
        img_base64 = load_image_as_base64(img_path)
        images.append({
            'path': img_path,
            'data': img_base64,
            'exists': img_base64 is not None,
        })
    
    return jsonify({
        'success': True,
        'index': index,
        'question': item.get('question'),
        'options': item.get('options'),
        'answer': item.get('answer'),
        'category': item.get('category'),
        'dataset': item.get('dataset'),
        'images': images,
        'metadata': item.get('metadata', {}),
    })


@app.route('/api/items')
def get_items():
    """Get filtered items"""
    if not data_loader:
        return jsonify({'success': False, 'error': 'No data loaded'}), 400
    
    category = request.args.get('category')
    dataset = request.args.get('dataset')
    limit = request.args.get('limit', type=int)
    offset = request.args.get('offset', default=0, type=int)
    
    items = data_loader.filter_items(category=category, dataset=dataset)
    
    # Apply pagination
    total = len(items)
    
    # If no limit specified, return all items (for initial load)
    # Otherwise apply the limit
    if limit is None:
        paginated_items = items[offset:]
        actual_limit = total - offset
    else:
        paginated_items = items[offset:offset + limit]
        actual_limit = limit
    
    # Convert to response format
    result = []
    for i, item in enumerate(paginated_items):
        result.append({
            'index': offset + i,
            'question': item.get('question')[:100] + '...' if len(item.get('question', '')) > 100 else item.get('question'),
            'category': item.get('category'),
            'dataset': item.get('dataset'),
            'answer': item.get('answer'),
            'num_images': len(item.get('visual', [])),
        })
    
    return jsonify({
        'success': True,
        'items': result,
        'total': total,
        'offset': offset,
        'limit': actual_limit,
    })


@app.route('/api/statistics')
def get_statistics():
    """Get dataset statistics"""
    if not data_loader:
        return jsonify({'success': False, 'error': 'No data loaded'}), 400
    
    stats = data_loader.get_statistics()
    
    return jsonify({
        'success': True,
        'statistics': stats,
    })


@app.route('/api/formats')
def get_formats():
    """Get available formats"""
    formats = list_formats()
    return jsonify({
        'success': True,
        'formats': formats,
    })


@app.route('/api/search')
def search():
    """Search items by question text"""
    if not data_loader:
        return jsonify({'success': False, 'error': 'No data loaded'}), 400
    
    query = request.args.get('q', '').lower()
    limit = request.args.get('limit', default=20, type=int)
    
    if not query:
        return jsonify({'success': True, 'items': []})
    
    results = []
    for i, item in enumerate(data_loader.data):
        if query in item.get('question', '').lower():
            results.append({
                'index': i,
                'question': item.get('question')[:100] + '...' if len(item.get('question', '')) > 100 else item.get('question'),
                'category': item.get('category'),
                'dataset': item.get('dataset'),
            })
            if len(results) >= limit:
                break
    
    return jsonify({
        'success': True,
        'items': results,
        'count': len(results),
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
