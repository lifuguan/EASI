#!/usr/bin/env python3
"""
测试脚本：验证多图解码和显示功能
"""

import pandas as pd
import ast
import base64
from PIL import Image
import io

def test_image_decoding():
    """测试图像解码功能"""
    print("=" * 60)
    print("测试多图解码功能")
    print("=" * 60)
    
    data_path = "/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--lmms-lab-si--EASI-Leaderboard-Data/snapshots/13f509c2fe4453b09f521a743a6be2986784ccad/MMSIBench_wo_circular.tsv"
    
    # 读取前10个样本
    df = pd.read_csv(data_path, sep='\t', nrows=10)
    
    print(f"\n读取了 {len(df)} 个样本\n")
    
    success_count = 0
    fail_count = 0
    
    for idx in range(len(df)):
        row = df.iloc[idx]
        try:
            # 解析图像列表
            image_list = ast.literal_eval(row['image'])
            num_images = len(image_list)
            
            # 尝试解码每张图片
            decoded_images = []
            for i, img_str in enumerate(image_list):
                image_data = base64.b64decode(img_str)
                image = Image.open(io.BytesIO(image_data))
                decoded_images.append(image)
            
            # 验证成功
            print(f"✅ 样本 #{row['index']:3d} | 类别: {row['category']:15s} | "
                  f"图片数: {num_images:2d} | "
                  f"尺寸: {[f'{img.size[0]}x{img.size[1]}' for img in decoded_images]}")
            success_count += 1
            
        except Exception as e:
            print(f"❌ 样本 #{row['index']:3d} | 解码失败: {str(e)}")
            fail_count += 1
    
    print("\n" + "=" * 60)
    print(f"测试结果: 成功 {success_count}/{len(df)}, 失败 {fail_count}/{len(df)}")
    print("=" * 60)
    
    return success_count == len(df)

def test_image_distribution():
    """测试图片数量分布"""
    print("\n" + "=" * 60)
    print("分析图片数量分布")
    print("=" * 60)
    
    data_path = "/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--lmms-lab-si--EASI-Leaderboard-Data/snapshots/13f509c2fe4453b09f521a743a6be2986784ccad/MMSIBench_wo_circular.tsv"
    
    # 读取所有样本
    df = pd.read_csv(data_path, sep='\t')
    
    # 计算每个样本的图片数量
    df['img_count'] = df['image'].apply(lambda x: len(ast.literal_eval(x)))
    
    print(f"\n总样本数: {len(df)}\n")
    
    # 统计分布
    distribution = df['img_count'].value_counts().sort_index()
    
    print("图片数量分布:")
    print("-" * 60)
    for num_imgs, count in distribution.items():
        percentage = count / len(df) * 100
        bar = "█" * int(percentage / 2)
        print(f"{num_imgs:2d}张图 | {count:4d}个样本 ({percentage:5.1f}%) | {bar}")
    
    print("-" * 60)
    print(f"平均图片数: {df['img_count'].mean():.2f}")
    print(f"最少图片数: {df['img_count'].min()}")
    print(f"最多图片数: {df['img_count'].max()}")
    
    # 按布局类型统计
    layout_2_or_less = len(df[df['img_count'] <= 2])
    layout_3_or_more = len(df[df['img_count'] > 2])
    
    print("\n布局类型分布:")
    print("-" * 60)
    print(f"左右布局 (≤2张图): {layout_2_or_less:4d}个样本 ({layout_2_or_less/len(df)*100:5.1f}%)")
    print(f"上下布局 (≥3张图): {layout_3_or_more:4d}个样本 ({layout_3_or_more/len(df)*100:5.1f}%)")
    
    print("=" * 60)

def test_category_image_relation():
    """测试类别与图片数量的关系"""
    print("\n" + "=" * 60)
    print("分析类别与图片数量的关系")
    print("=" * 60)
    
    data_path = "/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--lmms-lab-si--EASI-Leaderboard-Data/snapshots/13f509c2fe4453b09f521a743a6be2986784ccad/MMSIBench_wo_circular.tsv"
    
    df = pd.read_csv(data_path, sep='\t')
    df['img_count'] = df['image'].apply(lambda x: len(ast.literal_eval(x)))
    
    # 按类别统计
    category_stats = df.groupby('category').agg({
        'img_count': ['count', 'mean', 'min', 'max']
    }).round(2)
    
    print("\n各类别的图片统计:")
    print("-" * 60)
    print(f"{'类别':<20s} | 样本数 | 平均图片数 | 最少 | 最多")
    print("-" * 60)
    
    for category in category_stats.index:
        stats = category_stats.loc[category]
        count = int(stats[('img_count', 'count')])
        mean = stats[('img_count', 'mean')]
        min_img = int(stats[('img_count', 'min')])
        max_img = int(stats[('img_count', 'max')])
        print(f"{category:<20s} | {count:6d} | {mean:11.2f} | {min_img:4d} | {max_img:4d}")
    
    print("=" * 60)

if __name__ == "__main__":
    # 运行所有测试
    print("\n🧪 开始测试多图功能...\n")
    
    # 测试1: 图像解码
    decode_success = test_image_decoding()
    
    # 测试2: 图片分布
    test_image_distribution()
    
    # 测试3: 类别关系
    test_category_image_relation()
    
    print("\n" + "=" * 60)
    if decode_success:
        print("✅ 所有测试通过！多图功能正常工作。")
    else:
        print("⚠️  部分测试失败，请检查错误信息。")
    print("=" * 60 + "\n")
