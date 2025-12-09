# 📚 QA 数据集可视化系统 - 文档索引

## 🎯 快速导航

### 🚀 我想快速开始
👉 **[QUICK_START.md](QUICK_START.md)** - 30秒快速启动指南

### 📖 我想了解详细用法
👉 **[USAGE_GUIDE.md](USAGE_GUIDE.md)** - 完整的使用指南和API文档

### 🏗️ 我想了解系统架构
👉 **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - 项目总体概览和架构设计

### ✅ 我想查看项目完成情况
👉 **[COMPLETION_REPORT.md](COMPLETION_REPORT.md)** - 项目完成报告和测试结果

### 📝 我想了解基本信息
👉 **[README.md](README.md)** - 项目基本说明

---

## 📂 文件结构

```
eval_vis/
│
├── 📄 文档文件
│   ├── INDEX.md                    # 本文件 - 文档索引
│   ├── README.md                   # 项目基本说明
│   ├── QUICK_START.md              # 快速开始指南
│   ├── USAGE_GUIDE.md              # 详细使用指南
│   ├── PROJECT_SUMMARY.md          # 项目总体概览
│   └── COMPLETION_REPORT.md        # 项目完成报告
│
├── 🐍 Python核心文件
│   ├── __init__.py                 # 模块初始化
│   ├── app.py                      # Flask Web应用
│   ├── format_adapter.py           # 格式适配器系统
│   ├── data_loader.py              # 数据加载器
│   ├── statistics.py               # 统计计算模块
│   ├── run.py                      # Python启动脚本
│   ├── start.sh                    # Shell启动脚本
│   ├── examples.py                 # 使用示例
│   └── test_system.py              # 系统测试脚本
│
├── 🌐 前端文件
│   ├── templates/
│   │   └── index.html              # 主页面
│   └── static/
│       ├── style.css               # 样式表
│       └── app.js                  # 交互逻辑
│
└── ⚙️ 配置文件
    └── requirements.txt            # Python依赖
```

---

## 📋 文档详细说明

### 1. QUICK_START.md
**用途**：快速开始指南
**内容**：
- 30秒快速启动
- 基本使用步骤
- 常用命令
- 快速参考

**适合**：想快速上手的用户

---

### 2. USAGE_GUIDE.md
**用途**：详细使用指南
**内容**：
- 完整的使用步骤
- Web界面详细说明
- REST API文档
- 扩展系统指南
- 常见问题解答

**适合**：想深入了解系统的用户

---

### 3. PROJECT_SUMMARY.md
**用途**：项目总体概览
**内容**：
- 项目概述
- 系统架构
- 核心模块说明
- 统计指标详解
- 工作流程
- 扩展指南

**适合**：想了解系统设计的开发者

---

### 4. COMPLETION_REPORT.md
**用途**：项目完成报告
**内容**：
- 需求完成情况
- 系统架构
- 文件清单
- 测试结果
- 功能验证
- 性能指标

**适合**：想了解项目完成情况的管理者

---

### 5. README.md
**用途**：项目基本说明
**内容**：
- 功能特性
- 快速开始
- 使用指南
- 数据格式
- 扩展系统
- 项目结构

**适合**：初次接触项目的用户

---

## 🔍 按用途查找文档

### 我想...

| 需求 | 推荐文档 | 章节 |
|------|---------|------|
| 快速启动系统 | QUICK_START.md | 30秒快速启动 |
| 加载数据 | USAGE_GUIDE.md | 第一步：加载数据 |
| 浏览数据 | USAGE_GUIDE.md | 第三步：浏览数据列表 |
| 筛选和搜索 | USAGE_GUIDE.md | 第四步：筛选和搜索 |
| 使用API | USAGE_GUIDE.md | API使用 |
| 添加新格式 | USAGE_GUIDE.md | 扩展系统 |
| 了解架构 | PROJECT_SUMMARY.md | 系统架构 |
| 查看统计指标 | PROJECT_SUMMARY.md | 统计指标详解 |
| 了解完成情况 | COMPLETION_REPORT.md | 需求完成情况 |
| 查看测试结果 | COMPLETION_REPORT.md | 测试结果 |

---

## 🎓 学习路径

### 初级用户
1. 阅读 **QUICK_START.md** - 了解基本操作
2. 启动系统并加载示例数据
3. 在Web界面上进行基本操作

### 中级用户
1. 阅读 **USAGE_GUIDE.md** - 了解详细功能
2. 学习如何使用API
3. 尝试不同的筛选和搜索

### 高级用户
1. 阅读 **PROJECT_SUMMARY.md** - 了解系统架构
2. 查看源代码和示例
3. 实现自定义格式适配器
4. 添加新的统计指标

### 开发者
1. 阅读 **PROJECT_SUMMARY.md** - 了解架构
2. 查看 **examples.py** - 了解API使用
3. 查看源代码 - 理解实现细节
4. 运行 **test_system.py** - 验证功能

---

## 🔗 文档关系图

```
INDEX.md (本文件)
    ├─→ QUICK_START.md (快速开始)
    │   └─→ USAGE_GUIDE.md (详细使用)
    │       └─→ PROJECT_SUMMARY.md (系统架构)
    │
    ├─→ README.md (基本说明)
    │   └─→ USAGE_GUIDE.md (详细使用)
    │
    ├─→ COMPLETION_REPORT.md (完成报告)
    │   └─→ PROJECT_SUMMARY.md (系统架构)
    │
    └─→ 源代码文件
        ├─ app.py
        ├─ format_adapter.py
        ├─ data_loader.py
        ├─ statistics.py
        └─ ...
```

---

## 📞 获取帮助

### 问题排查步骤

1. **查看快速开始**
   - 文件：QUICK_START.md
   - 内容：常见问题和解决方案

2. **查看使用指南**
   - 文件：USAGE_GUIDE.md
   - 内容：常见问题解答

3. **查看项目总结**
   - 文件：PROJECT_SUMMARY.md
   - 内容：架构和扩展指南

4. **运行测试**
   - 命令：`python test_system.py`
   - 用途：验证系统功能

5. **查看示例**
   - 文件：examples.py
   - 命令：`python examples.py`
   - 用途：了解API使用

---

## 📊 文档统计

| 文档 | 大小 | 内容量 | 难度 |
|------|------|--------|------|
| QUICK_START.md | 3KB | 简洁 | ⭐ 简单 |
| README.md | 8KB | 中等 | ⭐⭐ 中等 |
| USAGE_GUIDE.md | 20KB | 详细 | ⭐⭐⭐ 复杂 |
| PROJECT_SUMMARY.md | 15KB | 详细 | ⭐⭐⭐ 复杂 |
| COMPLETION_REPORT.md | 12KB | 详细 | ⭐⭐ 中等 |

---

## 🎯 核心概念速查

### 格式适配器
- **文件**：format_adapter.py
- **文档**：USAGE_GUIDE.md - 扩展系统
- **示例**：examples.py - example_3_custom_format()

### 数据加载
- **文件**：data_loader.py
- **文档**：USAGE_GUIDE.md - 加载数据
- **示例**：examples.py - example_1_basic_loading()

### 统计计算
- **文件**：statistics.py
- **文档**：PROJECT_SUMMARY.md - 统计指标详解
- **示例**：examples.py - example_4_statistics()

### Web应用
- **文件**：app.py
- **文档**：USAGE_GUIDE.md - API使用
- **示例**：test_system.py

### 前端界面
- **文件**：templates/index.html, static/
- **文档**：USAGE_GUIDE.md - Web界面使用
- **示例**：访问 http://localhost:5000

---

## 🚀 快速命令参考

```bash
# 启动系统
./start.sh

# 运行测试
python test_system.py

# 查看示例
python examples.py

# 启动服务器（自定义端口）
python run.py --port 8080

# 调试模式
python run.py --debug
```

---

## 📝 文档维护

**最后更新**：2024年12月
**版本**：1.0.0
**状态**：✅ 完成

---

## 🎓 推荐阅读顺序

### 第一次使用
1. QUICK_START.md (5分钟)
2. 启动系统并加载数据 (5分钟)
3. 在Web界面上操作 (10分钟)

### 深入学习
1. USAGE_GUIDE.md (20分钟)
2. 查看示例代码 (10分钟)
3. 运行测试脚本 (5分钟)

### 系统开发
1. PROJECT_SUMMARY.md (20分钟)
2. 查看源代码 (30分钟)
3. 实现自定义功能 (60分钟)

---

**祝你使用愉快！如有问题，请参考相应的文档。**
