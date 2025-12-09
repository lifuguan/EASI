# EASI 数据可视化工具

<b>空间智能多模态大模型评估数据可视化平台</b>

[English](README.md) | 简体中文

<p align="center">
    <a href="https://arxiv.org/abs/2508.13142" target="_blank">
        <img alt="arXiv" src="https://img.shields.io/badge/arXiv-EASI-red?logo=arxiv" height="20" />
    </a>
    <a href="https://huggingface.co/spaces/lmms-lab-si/EASI-Leaderboard" target="_blank">
        <img alt="Data" src="https://img.shields.io/badge/%F0%9F%A4%97%20_EASI-Leaderboard-ffc107?color=ffc107&logoColor=white" height="20" />
    </a>
</p>

## 📋 概述

本项目提供两个强大的数据可视化工具，用于浏览和分析 EASI 空间智能评估数据集：

- **`eval_vis`** - 通用 QA 数据集可视化系统（Flask Web 应用）
- **`vis_mmsi`** - MMSI Bench 数据可视化平台（Streamlit 应用）

## 🎯 工具对比

| 特性 | eval_vis | vis_mmsi |
|------|----------|----------|
| **框架** | Flask | Streamlit |
| **支持格式** | 多格式适配器（SITE-Bench、自定义格式等） | TSV 格式（MMSI Bench） |
| **图像处理** | 支持本地路径、相对路径、Base64 | Base64 编码 |
| **视图模式** | 列表视图 + 详细视图 | 卡片视图 + 表格视图 |
| **搜索功能** | 全文搜索 + 分类筛选 | 关键词搜索 + 类别筛选 |
| **数据导出** | API 接口 | CSV/TXT 导出 |
| **适用场景** | 多源数据集、复杂格式 | MMSI Bench 专用 |

---

## 🚀 快速开始

### 方案 1：使用 eval_vis（推荐用于多格式数据）

#### 1️⃣ 安装依赖

```bash
cd /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/EASI/eval_vis
pip install -r requirements.txt
```

#### 2️⃣ 启动服务

```bash
# 方式一：直接运行
python run.py

# 方式二：指定主机和端口
python run.py --host 0.0.0.0 --port 5000

# 方式三：使用 conda 环境
conda activate /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/envs/sft
python run.py
```

#### 3️⃣ 访问应用

打开浏览器访问：`http://localhost:5000`

#### 4️⃣ 加载数据

1. 在左侧面板输入 JSON 文件路径
2. 选择数据格式（默认为 SITE-Bench）
3. 可选：输入图片基础路径
4. 可选：设置加载数量限制
5. 点击"加载数据"按钮

---

### 方案 2：使用 vis_mmsi（MMSI Bench 专用）

#### 1️⃣ 安装依赖

```bash
cd /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/EASI/vis_mmsi
pip install -r requirements.txt
```

#### 2️⃣ 启动应用

```bash
# 方式一：直接运行
streamlit run app.py

# 方式二：使用启动脚本
bash run.sh

# 方式三：指定端口
streamlit run app.py --server.port 8501
```

#### 3️⃣ 访问应用

应用将自动在浏览器中打开，默认地址为 `http://localhost:8501`

---

## 📖 详细使用指南

### eval_vis 功能说明

#### 数据加载

支持多种数据格式：

**SITE-Bench 格式**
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

**自定义格式**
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

#### 浏览和筛选

- **列表视图**：查看所有数据项的摘要
- **详细视图**：点击列表项查看完整信息
- **按类别筛选**：从下拉菜单选择特定类别
- **按数据集筛选**：从下拉菜单选择特定数据集
- **全文搜索**：在搜索框输入关键词，实时过滤结果

#### 统计信息

统计面板显示：
- 总项数
- 类别数和分布
- 数据集数和分布
- 平均问题长度
- 答案分布
- 选项数分布

---

### vis_mmsi 功能说明

#### 侧边栏功能

1. **数据统计**：显示总样本数和类别数
2. **类别筛选**：选择特定类别进行查看
3. **搜索功能**：在问题和答案中搜索关键词
4. **索引范围**：通过滑块选择要查看的数据范围
5. **类别分布图**：可视化各类别的样本数量

#### 主界面功能

1. **显示模式切换**
   - **卡片视图**：详细展示每个样本，包括图像、问题、答案和选项
   - **表格视图**：以表格形式展示数据，可自定义显示列

2. **分页浏览**：在卡片视图中支持分页，可自定义每页显示数量

3. **数据导出**
   - 导出筛选后的数据为 CSV 格式
   - 导出统计信息为 TXT 格式

---

## 🔧 API 端点（eval_vis）

### POST /api/load
加载 JSON 数据文件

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

---

## 📁 项目结构

```
EASI/
├── eval_vis/                    # QA 数据集可视化系统
│   ├── app.py                   # Flask 应用主文件
│   ├── run.py                   # 启动脚本
│   ├── format_adapter.py        # 格式适配器系统
│   ├── data_loader.py           # 数据加载器
│   ├── image_loader.py          # 图像加载器
│   ├── statistics.py            # 统计计算模块
│   ├── requirements.txt         # Python 依赖
│   ├── templates/
│   │   └── index.html          # 主页面
│   └── static/
│       ├── style.css           # 样式表
│       └── app.js              # 前端 JavaScript
│
└── vis_mmsi/                    # MMSI Bench 数据可视化平台
    ├── app.py                   # Streamlit 应用
    ├── requirements.txt         # Python 依赖
    ├── run.sh                   # 启动脚本
    └── README.md               # 详细文档
```

---

## 💡 使用示例

### 示例 1：加载 SITE-Bench 数据

```bash
cd eval_vis
python run.py --port 5000
```

然后在 Web 界面中：
1. 输入 JSON 文件路径：`/path/to/site_bench.json`
2. 选择格式：`site_bench`
3. 输入图片路径：`/path/to/images`
4. 点击"加载数据"

### 示例 2：加载 MMSI Bench 数据

```bash
cd vis_mmsi
streamlit run app.py
```

应用会自动加载配置的 MMSI Bench 数据集。

---

## ⚙️ 性能优化建议

1. **大数据集**：使用 `limit` 参数限制初始加载数量
2. **图片加载**：系统自动调整图片大小到 800px 以优化加载速度
3. **搜索性能**：对于超大数据集，考虑使用后端搜索索引

---

## 🐛 故障排除

### 图片无法加载
- 检查图片路径是否正确
- 确保提供了正确的基础路径
- 验证图片文件是否存在且可读

### 数据加载失败
- 检查 JSON 文件格式是否正确
- 验证选择的数据格式是否匹配
- 查看浏览器控制台的错误信息

### 性能问题
- 减少加载的数据项数量
- 清除浏览器缓存
- 检查服务器资源使用情况

---

## 📚 相关资源

- [EASI 论文](https://arxiv.org/abs/2508.13142)
- [EASI Leaderboard](https://huggingface.co/spaces/lmms-lab-si/EASI-Leaderboard)
- [MMSI Bench 数据集](https://huggingface.co/datasets/RunsenXu/MMSI-Bench)
- [SITE-Bench 数据集](https://huggingface.co/datasets/franky-veteran/SITE-Bench)

---

## 📝 许可证

MIT License

## 🤝 贡献

欢迎提交问题和改进建议！
