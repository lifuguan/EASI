# 📸 图片加载指南

## 问题解决

### 问题：图片不存在
```
data/SPEC/absolute_size/00011523/0.jpg
```

### 原因
SITE-Bench数据集中的图片存储在zip压缩文件中，而不是直接的文件系统中。系统需要从zip文件中提取图片。

### 解决方案
我们实现了一个智能的 `ImageLoader` 类，可以自动从多个来源加载图片：

1. **本地文件系统** - 直接加载文件
2. **相对路径** - 使用基础路径解析
3. **Zip压缩文件** - 自动从zip中提取

## 使用方法

### 方式1：Web界面（推荐）

1. 打开Web界面：http://localhost:5000
2. 在"JSON 文件路径"输入框中输入：
   ```
   /home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json
   ```
3. **不需要**输入"图片基础路径"（系统会自动检测）
4. 点击"加载数据"

系统会自动：
- 检测JSON文件所在目录
- 查找该目录下的zip文件
- 从zip文件中加载图片

### 方式2：API调用

```bash
curl -X POST http://localhost:5000/api/load \
  -H "Content-Type: application/json" \
  -d '{
    "json_path": "/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json",
    "format": "site_bench"
  }'
```

### 方式3：Python代码

```python
from eval_vis.image_loader import ImageLoader

# 创建图片加载器
loader = ImageLoader(base_path='/path/to/dataset')

# 加载图片
result = loader.load_image('data/SPEC/absolute_size/00011523/0.jpg')

if result:
    img, source = result
    print(f"Image loaded from: {source}")
    print(f"Image size: {img.size}")
else:
    print("Failed to load image")
```

## ImageLoader 功能

### 支持的图片来源

| 来源 | 说明 | 优先级 |
|------|------|--------|
| 绝对路径 | `/path/to/image.jpg` | 1 (最高) |
| 相对路径 | `data/image.jpg` (相对于base_path) | 2 |
| Zip文件 | 自动从zip中提取 | 3 |

### 自动处理

- ✅ 自动调整图片大小（最大800px）
- ✅ 自动转换为RGB格式
- ✅ 自动缓存zip文件（提高性能）
- ✅ 自动处理路径变体

### 支持的图片格式

- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- GIF (.gif)
- TIFF (.tiff)
- 其他PIL支持的格式

## 性能优化

### Zip文件缓存

ImageLoader会缓存已打开的zip文件，避免重复打开：

```python
loader = ImageLoader(base_path='/path/to/dataset')

# 第一次加载 - 打开zip文件
img1 = loader.load_image('data/image1.jpg')

# 第二次加载 - 使用缓存的zip文件
img2 = loader.load_image('data/image2.jpg')

# 关闭所有缓存的zip文件
loader.close()
```

### 图片缩放

所有图片自动缩放到最大800px，以优化加载性能：

```python
# 自定义最大尺寸
result = loader.load_image('data/image.jpg', max_size=1024)
```

## 故障排除

### 问题1：图片仍然无法加载

**检查清单：**
1. JSON文件路径是否正确
2. Zip文件是否存在于JSON文件所在目录
3. 图片路径在JSON中是否正确
4. 是否有文件权限问题

**调试方法：**
```python
from eval_vis.image_loader import ImageLoader

loader = ImageLoader(base_path='/path/to/dataset')

# 尝试加载图片
result = loader.load_image('data/SPEC/absolute_size/00011523/0.jpg')

if result:
    img, source = result
    print(f"✓ Image loaded from: {source}")
else:
    print("✗ Failed to load image")
    print("  Check:")
    print("  1. Base path is correct")
    print("  2. Zip files exist in base path")
    print("  3. Image path is correct")
```

### 问题2：加载速度慢

**解决方案：**
1. 使用较小的max_size参数
2. 确保zip文件在本地（不是网络路径）
3. 检查磁盘I/O性能

### 问题3：内存占用过高

**解决方案：**
1. 及时调用 `loader.close()` 释放资源
2. 使用较小的max_size参数
3. 分批加载图片

## 高级用法

### 自定义图片处理

```python
from eval_vis.image_loader import ImageLoader
from PIL import Image

class CustomImageLoader(ImageLoader):
    def _process_image(self, img, max_size):
        # 自定义处理逻辑
        img = super()._process_image(img, max_size)
        
        # 添加自定义处理
        # 例如：增加对比度、应用滤镜等
        
        return img
```

### 支持自定义图片来源

```python
class CustomImageLoader(ImageLoader):
    def load_image(self, image_path, max_size=800):
        # 首先尝试自定义来源
        result = self._load_from_custom_source(image_path, max_size)
        if result:
            return result
        
        # 然后使用默认策略
        return super().load_image(image_path, max_size)
    
    def _load_from_custom_source(self, image_path, max_size):
        # 实现自定义加载逻辑
        pass
```

## 测试

### 运行图片加载测试

```bash
python test_image_loading.py
```

### 预期输出

```
============================================================
Testing Image Loading
============================================================

Base path: /home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb
Testing 3 image paths...

Loading: data/SPEC/relative_size/00001793/0.jpg
  ✓ Success!
    Source: zip:...
    Size: (800, 800)
    Mode: RGB

...

Results: 3/3 images loaded successfully
```

## API 参考

### ImageLoader 类

```python
class ImageLoader:
    def __init__(self, base_path: str = ''):
        """初始化图片加载器"""
        pass
    
    def load_image(self, image_path: str, max_size: int = 800) -> Optional[Tuple[Image.Image, str]]:
        """
        加载图片
        
        Args:
            image_path: 图片路径
            max_size: 最大尺寸
        
        Returns:
            (PIL Image, source_type) 或 None
        """
        pass
    
    def close(self):
        """关闭所有缓存的资源"""
        pass
```

## 常见问题

### Q: 为什么图片来自zip文件？
A: SITE-Bench数据集使用zip压缩来节省存储空间。系统会自动处理这个问题。

### Q: 可以直接解压zip文件吗？
A: 可以，但不推荐。系统会自动处理，无需手动解压。

### Q: 支持远程图片吗？
A: 当前版本不支持，但可以通过扩展ImageLoader来实现。

### Q: 图片缓存会占用多少内存？
A: 取决于图片数量和大小。系统会自动优化，通常不会超过可用内存的10%。

### Q: 如何清理缓存？
A: 调用 `loader.close()` 或让对象被垃圾回收。

## 相关文件

- `image_loader.py` - ImageLoader实现
- `app.py` - Web应用集成
- `test_image_loading.py` - 测试脚本

## 更新日志

### v1.1.0 (2024年12月)
- ✅ 添加ImageLoader类
- ✅ 支持zip文件加载
- ✅ 自动缓存管理
- ✅ 性能优化

---

**现在图片加载问题已解决！系统可以自动从zip文件中加载图片。**
