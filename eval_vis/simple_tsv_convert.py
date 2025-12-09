#!/usr/bin/env python
"""
Simple TSV to JSON converter
"""

import csv
import json
import sys

# 增加CSV字段大小限制
csv.field_size_limit(sys.maxsize)

tsv_path = '/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--lmms-lab-si--EASI-Leaderboard-Data/snapshots/13f509c2fe4453b09f521a743a6be2986784ccad/MMSIBench_wo_circular.tsv'
json_path = '/tmp/MMSIBench_wo_circular.json'

print("\n" + "="*70)
print("📄 TSV文件转换")
print("="*70)

print(f"\n输入文件: {tsv_path}")
print(f"输出文件: {json_path}")

# 加载TSV
print("\n加载TSV文件...")
data = []

with open(tsv_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f, delimiter='\t')
    
    for i, row in enumerate(reader):
        data.append(row)

print(f"✓ 成功加载 {len(data)} 条数据")

# 显示第一条数据
if data:
    print(f"\n第一条数据的字段:")
    for key in data[0].keys():
        value = data[0][key]
        if len(str(value)) > 100:
            print(f"  - {key}: {str(value)[:100]}... (长度: {len(str(value))})")
        else:
            print(f"  - {key}: {value}")

# 保存为JSON
print(f"\n保存为JSON...")
with open(json_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✓ 已保存到: {json_path}")

print("\n" + "="*70)
print("✅ 转换完成！")
print("="*70)
print(f"\n现在可以在Web界面中加载这个JSON文件:")
print(f"  文件路径: {json_path}")
print(f"  数据格式: 选择 'tsv_base64' (需要先注册适配器)")
print("="*70 + "\n")
