# 🚀 快速开始指南

## 30秒快速启动

### 方式1：使用启动脚本（推荐）

```bash
cd /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/EASI/eval_vis
./start.sh
```

然后打开浏览器访问：**http://localhost:5000**

### 方式2：手动启动

```bash
# 进入目录
cd /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/EASI/eval_vis

# 激活环境
conda activate /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/envs/sft

# 安装依赖（首次）
pip install -r requirements.txt

# 启动服务器
python run.py
```

---

## 使用步骤

### 1️⃣ 加载数据

在Web界面左侧输入：

```
JSON 文件路径: /home/hadoop-aipnlp/.cache/huggingface/hub/datasets--franky-veteran--SITE-Bench/snapshots/076ffb4b57b48ca39fed3f466a2d7e2755754efb/image_test.json
数据格式: SITE-Bench
```

点击"加载数据"按钮

### 2️⃣ 查看统计

左侧面板自动显示：
- 总项数
- 类别分布
- 数据集分布
- 问题长度统计

### 3️⃣ 浏览数据

中间区域显示数据列表，点击任意项查看详细信息

### 4️⃣ 筛选和搜索

- 按类别筛选
- 按数据集筛选
- 输入关键词搜索

---

## 常用命令

```bash
# 启动服务器（默认端口5000）
python run.py

# 指定端口
python run.py --port 8080

# 调试模式
python run.py --debug

# 运行测试
python test_system.py

# 查看示例
python examples.py
```

---

## 文件位置

```
项目目录: /mnt/dolphinfs/ssd_pool/docker/user/hadoop-hldy-nlp/3A/multimodal/lihao205/EASI/eval_vis/

核心文件:
├── app.py              # Web应用
├── format_adapter.py   # 格式适配器
├── data_loader.py      # 数据加载
├── statistics.py       # 统计计算
├── templates/index.html # 前端页面
└── static/             # CSS和JavaScript
```

---

## API 快速参考

### 加载数据
```bash
curl -X POST http://localhost:5000/api/load \
  -H "Content-Type: application/json" \
  -d '{
    "json_path": "/path/to/data.json",
    "format": "site_bench"
  }'
```

### 获取统计
```bash
curl http://localhost:5000/api/statistics
```

### 获取项详情
```bash
curl http://localhost:5000/api/item/0
```

### 搜索
```bash
curl "http://localhost:5000/api/search?q=keyword"
```

---

## 支持的数据格式

### SITE-Bench 格式
```json
{
  "question": "问题文本",
  "options": ["<image>", "<image>", "<image>"],
  "answer": "A",
  "category": "类别",
  "dataset": "数据集",
  "visual": ["path/to/img1.jpg", "path/to/img2.jpg", "path/to/img3.jpg"]
}
```

### 自定义格式
使用 `GenericAdapter` 支持不同的字段名

---

## 故障排除

### 问题：图片无法加载
**解决**：检查图片路径，设置正确的基础路径

### 问题：加载很慢
**解决**：使用 `limit` 参数限制加载数量

### 问题：端口被占用
**解决**：使用 `--port` 参数指定其他端口

### 问题：依赖缺失
**解决**：运行 `pip install -r requirements.txt`

---

## 关键特性

| 特性 | 说明 |
|------|------|
| 📊 统计分析 | 自动计算15+个关键指标 |
| 🔍 搜索筛选 | 按类别、数据集、关键词筛选 |
| 🖼️ 图片预览 | 自动加载和缩放图片 |
| 📱 响应式 | 支持桌面和移动设备 |
| 🔌 REST API | 完整的API接口 |
| 🎨 可扩展 | 支持自定义格式和指标 |

---

## 下一步

- 📖 查看详细文档：`USAGE_GUIDE.md`
- 🔧 了解架构：`PROJECT_SUMMARY.md`
- 💻 查看示例：`examples.py`
- 🧪 运行测试：`test_system.py`

---

**提示**：首次使用建议先运行 `python examples.py` 了解系统功能
