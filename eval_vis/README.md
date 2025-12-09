# QA 数据集可视化系统

一个功能强大的Web应用，用于可视化和分析QA数据集。支持多种JSON标注格式，提供实时统计、交互式浏览和高级搜索功能。

## 功能特性

✅ **多格式支持** - 可扩展的格式适配器系统，支持不同的JSON标注格式
✅ **实时统计** - 自动计算数据集的关键指标
✅ **交互式浏览** - 直观的UI用于浏览QA和对应的图片
✅ **高级筛选** - 按类别、数据集筛选，支持全文搜索
✅ **元数据展示** - 详细的问题、选项、答案和来源信息
✅ **响应式设计** - 支持桌面和移动设备

## 快速开始

### 1. 安装依赖

```bash
cd /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/EASI/eval_vis
pip install -r requirements.txt
```

### 2. 启动服务器

使用conda环境启动：

```bash
conda activate /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/envs/sft
python run.py --host 0.0.0.0 --port 5000
```

或者直接运行：

```bash
python run.py
```

### 3. 访问Web界面

打开浏览器访问：`http://localhost:5000`

## 使用指南

### 加载数据

1. 在左侧面板输入JSON文件路径
2. 选择数据格式（默认为SITE-Bench）
3. 可选：输入图片基础路径（用于解析相对路径）
4. 可选：设置加载数量限制
5. 点击"加载数据"按钮

### 浏览数据

- **列表视图**：查看所有数据项的摘要
- **详细视图**：点击列表项查看完整信息，包括：
  - 完整问题文本
  - 所有选项对应的图片
  - 选项文本
  - 正确答案
  - 元数据（类别、数据集等）

### 筛选和搜索

- **按类别筛选**：从下拉菜单选择特定类别
- **按数据集筛选**：从下拉菜单选择特定数据集
- **全文搜索**：在搜索框输入关键词，实时过滤结果

### 查看统计信息

统计面板显示：
- 总项数
- 类别数和分布
- 数据集数和分布
- 平均问题长度
- 答案分布
- 选项数分布

## 数据格式

### SITE-Bench 格式

```json
[
  {
    "question": "问题文本",
    "options": ["<image>", "<image>", "<image>"],
    "answer": "A",
    "category": "类别名称",
    "dataset": "数据集名称",
    "visual": [
      "path/to/image1.jpg",
      "path/to/image2.jpg",
      "path/to/image3.jpg"
    ]
  }
]
```

### 自定义格式

可以通过`GenericAdapter`支持自定义字段映射：

```python
from eval_vis.format_adapter import GenericAdapter, register_format

adapter = GenericAdapter(
    question_key='q',
    options_key='opts',
    answer_key='ans',
    category_key='cat',
    dataset_key='ds',
    visual_key='imgs'
)
register_format(adapter)
```

## 扩展系统

### 添加新的格式适配器

1. 继承`FormatAdapter`基类
2. 实现`parse_item()`和`validate_item()`方法
3. 注册适配器

```python
from eval_vis.format_adapter import FormatAdapter, register_format

class MyFormatAdapter(FormatAdapter):
    format_name = "my_format"
    
    def parse_item(self, item):
        # 解析逻辑
        return {
            'question': item.get('q'),
            'options': item.get('opts'),
            'answer': item.get('ans'),
            'category': item.get('cat'),
            'dataset': item.get('ds'),
            'visual': item.get('imgs'),
            'metadata': {}
        }
    
    def validate_item(self, item):
        # 验证逻辑
        return all(k in item for k in ['q', 'opts', 'ans', 'cat', 'ds', 'imgs'])

register_format(MyFormatAdapter())
```

### 添加新的统计指标

编辑`statistics.py`中的`StatisticsCalculator`类，添加新的计算方法。

## API 端点

### POST /api/load
加载JSON数据文件

**请求体：**
```json
{
  "json_path": "/path/to/data.json",
  "base_path": "/path/to/images",
  "format": "site_bench",
  "limit": 1000
}
```

### GET /api/item/<index>
获取指定索引的数据项详情

### GET /api/items
获取数据项列表（支持分页和筛选）

**查询参数：**
- `category`: 按类别筛选
- `dataset`: 按数据集筛选
- `limit`: 每页项数
- `offset`: 分页偏移

### GET /api/statistics
获取数据集统计信息

### GET /api/search
搜索数据项

**查询参数：**
- `q`: 搜索关键词
- `limit`: 返回结果数量

### GET /api/formats
获取可用的数据格式列表

## 项目结构

```
eval_vis/
├── __init__.py              # 模块初始化
├── app.py                   # Flask应用主文件
├── run.py                   # 启动脚本
├── format_adapter.py        # 格式适配器系统
├── data_loader.py           # 数据加载器
├── statistics.py            # 统计计算模块
├── requirements.txt         # Python依赖
├── templates/
│   └── index.html          # 主页面
└── static/
    ├── style.css           # 样式表
    └── app.js              # 前端JavaScript
```

## 性能优化建议

1. **大数据集**：使用`limit`参数限制初始加载数量
2. **图片加载**：系统自动调整图片大小到800px以优化加载速度
3. **搜索性能**：对于超大数据集，考虑使用后端搜索索引

## 故障排除

### 图片无法加载
- 检查图片路径是否正确
- 确保提供了正确的基础路径
- 验证图片文件是否存在且可读

### 数据加载失败
- 检查JSON文件格式是否正确
- 验证选择的数据格式是否匹配
- 查看浏览器控制台的错误信息

### 性能问题
- 减少加载的数据项数量
- 清除浏览器缓存
- 检查服务器资源使用情况

## 许可证

MIT License

## 贡献

欢迎提交问题和改进建议！
