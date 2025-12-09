import pandas as pd
import streamlit as st
from PIL import Image
import io
import base64
import re
import json
from collections import Counter

# 设置页面配置
st.set_page_config(
    page_title="MMSI Bench 数据可视化",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stat-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    .stat-number {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
    }
    .stat-label {
        font-size: 1rem;
        color: #666;
    }
    .image-container {
        border: 1px solid #e0e0e0;
        border-radius: 0.3rem;
        padding: 0.5rem;
        background-color: white;
    }
    .question-text {
        margin: 0.5rem 0;
        padding: 0;
    }
    .answer-text {
        margin: 0.5rem 0;
        padding: 0;
    }
    /* 减少streamlit默认的间距 */
    .element-container {
        margin-bottom: 0.5rem !important;
    }
    .stMarkdown {
        margin-bottom: 0.3rem !important;
    }
    h3 {
        margin-top: 0.5rem !important;
        margin-bottom: 0.5rem !important;
    }
</style>
""", unsafe_allow_html=True)

# 缓存数据加载
@st.cache_data
def load_data():
    """加载TSV数据"""
    data_path = "/home/hadoop-aipnlp/.cache/huggingface/hub/datasets--lmms-lab-si--EASI-Leaderboard-Data/snapshots/13f509c2fe4453b09f521a743a6be2986784ccad/MMSIBench_wo_circular.tsv"
    df = pd.read_csv(data_path, sep='\t')
    return df

def decode_images(image_str):
    """解码base64图像,支持单图和多图"""
    try:
        import ast
        # 解析列表格式的图像字符串
        image_list = ast.literal_eval(image_str)
        if not isinstance(image_list, list):
            image_list = [image_list]
        
        images = []
        for img_str in image_list:
            # 解码base64
            image_data = base64.b64decode(img_str)
            # 转换为PIL Image
            image = Image.open(io.BytesIO(image_data))
            images.append(image)
        
        return images
    except Exception as e:
        st.error(f"图像解码失败: {str(e)}")
        return []

def analyze_question_type(question):
    """分析问题类型"""
    question_lower = question.lower()
    
    if any(word in question_lower for word in ['what', '什么', 'which', '哪个', 'how many', '多少']):
        return '事实性问题'
    elif any(word in question_lower for word in ['why', '为什么', 'how', '怎样', '如何']):
        return '解释性问题'
    elif any(word in question_lower for word in ['is', '是', 'are', 'do', '做', 'does', 'can', '能']):
        return '是非问题'
    elif any(word in question_lower for word in ['compare', '比较', 'difference', '区别', 'similar', '相似']):
        return '比较问题'
    else:
        return '其他问题'

def analyze_answer_type(answer):
    """分析答案类型"""
    answer_str = str(answer).strip()
    
    if len(answer_str) <= 5:
        return '简短答案'
    elif len(answer_str) <= 50:
        return '中等答案'
    else:
        return '长答案'

def convert_to_sharegpt_format(df):
    """将数据转换为ShareGPT格式的JSON"""
    import ast
    sharegpt_data = []
    
    for idx, row in df.iterrows():
        # 构建选项列表
        answers = []
        if pd.notna(row.get('A')):
            answers.append(str(row['A']))
        if pd.notna(row.get('B')):
            answers.append(str(row['B']))
        if pd.notna(row.get('C')):
            answers.append(str(row['C']))
        if pd.notna(row.get('D')):
            answers.append(str(row['D']))
        
        # 构建对话中的选项文本
        if answers:
            options_text = " or ".join([f'"{opt}"' for opt in answers])
            question_with_options = f"{row['question']} Answer the question using a single word or phrase. Choose between the following options: {options_text}."
        else:
            question_with_options = row['question']
        
        # 获取图片数量
        try:
            image_list = ast.literal_eval(row['image'])
            if not isinstance(image_list, list):
                image_list = [image_list]
            num_images = len(image_list)
        except:
            num_images = 1
        
        # 根据实际图片数量生成图片路径列表
        image_paths = []
        for i in range(num_images):
            image_path = f"images/train/{str(row['index']).zfill(3)}/train_{str(row['index']).zfill(6)}_{i}.jpg"
            image_paths.append(image_path)
        
        # 构建ShareGPT格式的数据项
        item = {
            "image": image_paths,
            "question": row['question'],
            "answers": answers if answers else [],
            "question_type": row.get('category', 'other'),
            "correct_answer": str(row['answer']),
            "conversations": [
                {
                    "from": "human",
                    "value": question_with_options
                },
                {
                    "from": "gpt",
                    "value": str(row['answer'])
                }
            ]
        }
        
        sharegpt_data.append(item)
    
    return json.dumps(sharegpt_data, ensure_ascii=False, indent=2)

def analyze_category_meanings(df):
    """分析类别的含义和统计"""
    category_stats = {}
    
    for category in df['category'].unique():
        cat_df = df[df['category'] == category]
        
        # 获取样本
        samples = cat_df.head(3)['question'].tolist()
        
        category_stats[category] = {
            'count': len(cat_df),
            'percentage': f"{len(cat_df) / len(df) * 100:.1f}%",
            'avg_img_count': cat_df['img_count'].mean(),
            'samples': samples
        }
    
    return category_stats

def page_analysis(df):
    """分析页面"""
    st.markdown('<div class="main-header">📊 数据分析与类别研究</div>', unsafe_allow_html=True)
    
    # 计算图片数量
    import ast
    df['img_count'] = df['image'].apply(lambda x: len(ast.literal_eval(x)))
    
    # 分析问题和答案类型
    df['question_type'] = df['question'].apply(analyze_question_type)
    df['answer_type'] = df['answer'].apply(analyze_answer_type)
    
    # 创建标签页
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📂 类别分析",
        "❓ 问题类型分析",
        "✅ 答案类型分析",
        "🔗 交叉分析",
        "📈 详细统计"
    ])
    
    # 标签页1：类别分析
    with tab1:
        st.header("类别分析与含义")
        
        category_stats = analyze_category_meanings(df)
        
        # 类别分布柱状图
        col1, col2 = st.columns([2, 1])
        with col1:
            category_counts = df['category'].value_counts()
            st.bar_chart(category_counts)
        
        with col2:
            st.metric("总类别数", df['category'].nunique())
            st.metric("最多样本类别", category_counts.index[0])
            st.metric("最少样本类别", category_counts.index[-1])
        
        st.markdown("---")
        
        # 详细类别信息
        st.subheader("各类别详细信息")
        
        for category in sorted(df['category'].unique()):
            with st.expander(f"📁 {category} (样本数: {category_stats[category]['count']})"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("样本数", category_stats[category]['count'])
                
                with col2:
                    st.metric("占比", category_stats[category]['percentage'])
                
                with col3:
                    st.metric("平均图片数", f"{category_stats[category]['avg_img_count']:.2f}")
                
                st.markdown("**示例问题：**")
                for i, sample in enumerate(category_stats[category]['samples'], 1):
                    st.write(f"{i}. {sample}")
                
                # 下载按钮
                st.markdown("---")
                cat_data = df[df['category'] == category]
                
                col_dl1, col_dl2 = st.columns(2)
                with col_dl1:
                    csv = cat_data[['index', 'category', 'question', 'answer', 'g_index', 'img_count']].to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label=f"📥 下载 {category} 数据 (CSV)",
                        data=csv,
                        file_name=f"category_{category}.csv",
                        mime="text/csv",
                        key=f"download_category_{category}_csv"
                    )
                
                with col_dl2:
                    json_data = convert_to_sharegpt_format(cat_data)
                    st.download_button(
                        label=f"📥 下载 {category} 数据 (JSON)",
                        data=json_data,
                        file_name=f"category_{category}_sharegpt.json",
                        mime="application/json",
                        key=f"download_category_{category}_json"
                    )
    
    # 标签页2：问题类型分析
    with tab2:
        st.header("问题类型分析")
        
        question_type_counts = df['question_type'].value_counts()
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.bar_chart(question_type_counts)
        
        with col2:
            for qtype, count in question_type_counts.items():
                st.metric(qtype, f"{count} ({count/len(df)*100:.1f}%)")
        
        st.markdown("---")
        
        # 问题类型详细分析
        st.subheader("问题类型详细分析")
        
        for qtype in sorted(df['question_type'].unique()):
            type_df = df[df['question_type'] == qtype]
            
            with st.expander(f"🔍 {qtype} (共 {len(type_df)} 个)"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("数量", len(type_df))
                    st.metric("占比", f"{len(type_df)/len(df)*100:.1f}%")
                
                with col2:
                    st.metric("涉及类别数", type_df['category'].nunique())
                    st.metric("平均图片数", f"{type_df['img_count'].mean():.2f}")
                
                st.markdown("**示例问题：**")
                samples = type_df['question'].head(5).tolist()
                for i, sample in enumerate(samples, 1):
                    st.write(f"{i}. {sample}")
                
                # 下载按钮
                st.markdown("---")
                
                col_dl1, col_dl2 = st.columns(2)
                with col_dl1:
                    export_data = type_df[['index', 'category', 'question', 'answer', 'question_type', 'img_count']]
                    csv = export_data.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label=f"📥 下载 {qtype} 数据 (CSV)",
                        data=csv,
                        file_name=f"question_type_{qtype}.csv",
                        mime="text/csv",
                        key=f"download_qtype_{qtype}_csv"
                    )
                
                with col_dl2:
                    json_data = convert_to_sharegpt_format(type_df)
                    st.download_button(
                        label=f"📥 下载 {qtype} 数据 (JSON)",
                        data=json_data,
                        file_name=f"question_type_{qtype}_sharegpt.json",
                        mime="application/json",
                        key=f"download_qtype_{qtype}_json"
                    )
    
    # 标签页3：答案类型分析
    with tab3:
        st.header("答案类型分析")
        
        answer_type_counts = df['answer_type'].value_counts()
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.bar_chart(answer_type_counts)
        
        with col2:
            for atype, count in answer_type_counts.items():
                st.metric(atype, f"{count} ({count/len(df)*100:.1f}%)")
        
        st.markdown("---")
        
        # 答案类型详细分析
        st.subheader("答案类型详细分析")
        
        for atype in sorted(df['answer_type'].unique()):
            type_df = df[df['answer_type'] == atype]
            
            with st.expander(f"📝 {atype} (共 {len(type_df)} 个)"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("数量", len(type_df))
                    st.metric("占比", f"{len(type_df)/len(df)*100:.1f}%")
                
                with col2:
                    st.metric("涉及类别数", type_df['category'].nunique())
                    st.metric("平均答案长度", f"{type_df['answer'].str.len().mean():.0f} 字符")
                
                st.markdown("**示例答案：**")
                samples = type_df['answer'].head(5).tolist()
                for i, sample in enumerate(samples, 1):
                    st.write(f"{i}. {sample}")
                
                # 下载按钮
                st.markdown("---")
                
                col_dl1, col_dl2 = st.columns(2)
                with col_dl1:
                    export_data = type_df[['index', 'category', 'question', 'answer', 'answer_type', 'img_count']]
                    csv = export_data.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label=f"📥 下载 {atype} 数据 (CSV)",
                        data=csv,
                        file_name=f"answer_type_{atype}.csv",
                        mime="text/csv",
                        key=f"download_atype_{atype}_csv"
                    )
                
                with col_dl2:
                    json_data = convert_to_sharegpt_format(type_df)
                    st.download_button(
                        label=f"📥 下载 {atype} 数据 (JSON)",
                        data=json_data,
                        file_name=f"answer_type_{atype}_sharegpt.json",
                        mime="application/json",
                        key=f"download_atype_{atype}_json"
                    )
    
    # 标签页4：交叉分析
    with tab4:
        st.header("交叉分析")
        
        # 类别与问题类型的关系
        st.subheader("类别 vs 问题类型")
        
        cross_tab_q = pd.crosstab(df['category'], df['question_type'])
        st.dataframe(cross_tab_q, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            csv = cross_tab_q.to_csv().encode('utf-8')
            st.download_button(
                label="📥 下载 类别vs问题类型 (CSV)",
                data=csv,
                file_name="cross_category_question_type.csv",
                mime="text/csv",
                key="download_cross_q"
            )
        
        st.markdown("---")
        
        # 类别与答案类型的关系
        st.subheader("类别 vs 答案类型")
        
        cross_tab_a = pd.crosstab(df['category'], df['answer_type'])
        st.dataframe(cross_tab_a, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            csv = cross_tab_a.to_csv().encode('utf-8')
            st.download_button(
                label="📥 下载 类别vs答案类型 (CSV)",
                data=csv,
                file_name="cross_category_answer_type.csv",
                mime="text/csv",
                key="download_cross_a"
            )
        
        st.markdown("---")
        
        # 问题类型与答案类型的关系
        st.subheader("问题类型 vs 答案类型")
        
        cross_tab_qa = pd.crosstab(df['question_type'], df['answer_type'])
        st.dataframe(cross_tab_qa, use_container_width=True)
        
        col1, col2 = st.columns(2)
        with col1:
            csv = cross_tab_qa.to_csv().encode('utf-8')
            st.download_button(
                label="📥 下载 问题类型vs答案类型 (CSV)",
                data=csv,
                file_name="cross_question_answer_type.csv",
                mime="text/csv",
                key="download_cross_qa"
            )
    
    # 标签页5：详细统计
    with tab5:
        st.header("详细统计信息")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("总样本数", len(df))
            st.metric("总类别数", df['category'].nunique())
            st.metric("总问题类型数", df['question_type'].nunique())
        
        with col2:
            st.metric("总答案类型数", df['answer_type'].nunique())
            st.metric("平均图片数", f"{df['img_count'].mean():.2f}")
            st.metric("最多图片数", df['img_count'].max())
        
        with col3:
            st.metric("平均答案长度", f"{df['answer'].str.len().mean():.0f} 字符")
            st.metric("最长答案", f"{df['answer'].str.len().max()} 字符")
            st.metric("最短答案", f"{df['answer'].str.len().min()} 字符")
        
        st.markdown("---")
        
        # 导出分析结果
        st.subheader("导出分析结果")
        
        # 创建分析报告
        analysis_report = {
            "总体统计": {
                "总样本数": len(df),
                "总类别数": df['category'].nunique(),
                "总问题类型数": df['question_type'].nunique(),
                "总答案类型数": df['answer_type'].nunique(),
            },
            "类别分布": df['category'].value_counts().to_dict(),
            "问题类型分布": df['question_type'].value_counts().to_dict(),
            "答案类型分布": df['answer_type'].value_counts().to_dict(),
        }
        
        report_json = json.dumps(analysis_report, ensure_ascii=False, indent=2)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.download_button(
                label="📥 下载分析报告 (JSON)",
                data=report_json,
                file_name="analysis_report.json",
                mime="application/json"
            )
        
        with col2:
            # 导出带有类型标签的数据
            export_df = df[['index', 'category', 'question', 'answer', 'question_type', 'answer_type', 'img_count']].copy()
            csv = export_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 下载标注数据 (CSV)",
                data=csv,
                file_name="annotated_data.csv",
                mime="text/csv"
            )
        
        with col3:
            # 导出ShareGPT格式的完整数据
            json_data = convert_to_sharegpt_format(df)
            st.download_button(
                label="📥 下载完整数据 (ShareGPT JSON)",
                data=json_data,
                file_name="complete_data_sharegpt.json",
                mime="application/json"
            )

def main():
    # 加载数据
    with st.spinner('正在加载数据...'):
        df = load_data()
    
    # 侧边栏页面导航
    with st.sidebar:
        st.markdown("---")
        st.header("🗂️ 页面导航")
        page = st.radio(
            "选择页面",
            ["📋 数据浏览", "📊 数据分析"],
            label_visibility="collapsed"
        )
        st.markdown("---")
    
    # 根据选择的页面显示内容
    if page == "📋 数据浏览":
        page_browse(df)
    else:
        page_analysis(df)

def page_browse(df):
    """数据浏览页面"""
    # 标题
    st.markdown('<div class="main-header">🖼️ MMSI Bench 数据可视化平台</div>', unsafe_allow_html=True)
    
    # 计算图片数量
    import ast
    df['img_count'] = df['image'].apply(lambda x: len(ast.literal_eval(x)))
    multi_img_count = len(df[df['img_count'] > 1])
    
    # 侧边栏 - 统计信息和筛选
    with st.sidebar:
        st.markdown("---")
        st.header("📊 数据统计")
        
        # 统计信息
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-number">{len(df)}</div>
                <div class="stat-label">总样本数</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-number">{df['category'].nunique()}</div>
                <div class="stat-label">类别数</div>
            </div>
            """, unsafe_allow_html=True)
        
        # 多图统计
        col3, col4 = st.columns(2)
        with col3:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-number">{multi_img_count}</div>
                <div class="stat-label">多图样本</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-number">{df['img_count'].max()}</div>
                <div class="stat-label">最多图片数</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # 筛选选项
        st.header("🔍 筛选选项")
        
        # 类别筛选
        categories = ['全部'] + sorted(df['category'].unique().tolist())
        selected_category = st.selectbox("选择类别", categories)
        
        # 搜索框
        search_query = st.text_input("🔎 搜索问题或答案", "")
        
        # 多图筛选
        show_multi_only = st.checkbox("🖼️ 仅显示多图样本", value=False)
        
        # 索引范围筛选
        st.subheader("索引范围")
        min_idx = int(df['index'].min())
        max_idx = int(df['index'].max())
        idx_range = st.slider("选择索引范围", min_idx, max_idx, (min_idx, min_idx + 50))
        
        st.markdown("---")
        
        # 类别分布
        st.header("📈 类别分布")
        category_counts = df['category'].value_counts()
        st.bar_chart(category_counts)
    
    # 应用筛选
    filtered_df = df.copy()
    
    if selected_category != '全部':
        filtered_df = filtered_df[filtered_df['category'] == selected_category]
    
    if search_query:
        filtered_df = filtered_df[
            filtered_df['question'].str.contains(search_query, case=False, na=False) |
            filtered_df['answer'].str.contains(search_query, case=False, na=False)
        ]
    
    if show_multi_only:
        filtered_df = filtered_df[filtered_df['img_count'] > 1]
    
    filtered_df = filtered_df[
        (filtered_df['index'] >= idx_range[0]) & 
        (filtered_df['index'] <= idx_range[1])
    ]
    
    # 主内容区域
    st.header(f"📋 数据浏览 (共 {len(filtered_df)} 条记录)")
    
    if len(filtered_df) == 0:
        st.warning("没有找到符合条件的数据")
        return
    
    # 显示模式选择
    view_mode = st.radio("显示模式", ["卡片视图", "表格视图"], horizontal=True)
    
    if view_mode == "卡片视图":
        # 每页显示数量
        items_per_page = st.selectbox("每页显示数量", [5, 10, 20, 50], index=1)
        
        # 分页
        total_pages = (len(filtered_df) - 1) // items_per_page + 1
        page = st.number_input("页码", min_value=1, max_value=total_pages, value=1)
        
        start_idx = (page - 1) * items_per_page
        end_idx = min(start_idx + items_per_page, len(filtered_df))
        
        page_df = filtered_df.iloc[start_idx:end_idx]
        
        # 显示卡片
        for idx, row in page_df.iterrows():
            with st.container():
                # 解码图像
                images = decode_images(row['image'])
                num_images = len(images) if images else 0
                
                # 根据图片数量调整布局
                if num_images <= 2:
                    # 2张图或更少：左右布局
                    col1, col2 = st.columns([1, 2])
                    with col1:
                        st.markdown('<div class="image-container">', unsafe_allow_html=True)
                        if images:
                            st.markdown(f"**🖼️ 共 {num_images} 张图片**")
                            # 使用网格布局显示图片
                            img_cols = st.columns(min(num_images, 2))
                            for i, img in enumerate(images):
                                with img_cols[i % 2]:
                                    st.image(img, caption=f"图 {i+1}", use_container_width=True)
                        else:
                            st.info("图像加载失败")
                        st.markdown('</div>', unsafe_allow_html=True)
                else:
                    # 3张图或更多：上下布局
                    # 先显示图片
                    st.markdown('<div class="image-container">', unsafe_allow_html=True)
                    st.markdown(f"**🖼️ 共 {num_images} 张图片**")
                    # 使用网格布局，每行最多3张
                    num_cols = min(3, num_images)
                    for row_start in range(0, num_images, num_cols):
                        img_cols = st.columns(num_cols)
                        for i in range(num_cols):
                            img_idx = row_start + i
                            if img_idx < num_images:
                                with img_cols[i]:
                                    st.image(images[img_idx], caption=f"图 {img_idx+1}", use_container_width=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                    st.markdown("---")
                    # 然后显示文本信息
                    col1, col2 = st.columns([1, 1])
                
                # 显示文本信息（对于多图情况，col1和col2已经在上面定义了）
                if num_images <= 2:
                    info_col = col2
                else:
                    info_col = col1
                
                with info_col:
                    st.subheader(f"📝 样本 #{row['index']}")
                    col_a, col_b, col_c = st.columns(3)
                    with col_a:
                        st.markdown(f"**类别:** `{row['category']}`")
                    with col_b:
                        st.markdown(f"**G-Index:** `{row['g_index']}`")
                    with col_c:
                        st.markdown(f"**图片:** `{row['img_count']}` 张")
                    
                    # 问题 - 去掉背景框
                    st.markdown(f"**❓ 问题:** {row['question']}")
                    
                    # 答案 - 去掉背景框
                    st.markdown(f"**✅ 答案:** `{row['answer']}`")
                    
                    # 选项 - 更紧凑的显示
                    if pd.notna(row['A']):
                        with st.expander("📋 选项"):
                            st.markdown(f"**A:** {row['A']}  \n**B:** {row['B']}  \n**C:** {row['C']}  \n**D:** {row['D']}")
                
                # 对于多图情况，在col2显示额外信息
                if num_images > 2:
                    with col2:
                        st.info(f"💡 此样本包含 {num_images} 张图片，请结合所有图片理解问题")
                
                st.markdown("---")
        
        # 分页信息
        st.info(f"第 {page} / {total_pages} 页 | 显示 {start_idx + 1}-{end_idx} / {len(filtered_df)} 条记录")
    
    else:  # 表格视图
        # 选择要显示的列
        display_columns = st.multiselect(
            "选择要显示的列",
            ['index', 'question', 'answer', 'category', 'A', 'B', 'C', 'D', 'g_index'],
            default=['index', 'question', 'answer', 'category']
        )
        
        if display_columns:
            st.dataframe(
                filtered_df[display_columns],
                use_container_width=True,
                height=600
            )
        else:
            st.warning("请至少选择一列进行显示")
    
    # 下载功能
    st.markdown("---")
    st.header("💾 数据导出")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # 导出筛选后的数据 (CSV)
        csv = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 下载筛选后的数据 (CSV)",
            data=csv,
            file_name="filtered_mmsi_data.csv",
            mime="text/csv"
        )
    
    with col2:
        # 导出ShareGPT格式的JSON
        json_data = convert_to_sharegpt_format(filtered_df)
        st.download_button(
            label="📥 下载 ShareGPT 格式 (JSON)",
            data=json_data,
            file_name="filtered_mmsi_sharegpt.json",
            mime="application/json"
        )
    
    with col3:
        # 导出统计信息
        stats = {
            "总样本数": len(filtered_df),
            "类别数": filtered_df['category'].nunique(),
            "类别分布": filtered_df['category'].value_counts().to_dict()
        }
        stats_str = str(stats)
        st.download_button(
            label="📊 下载统计信息 (TXT)",
            data=stats_str,
            file_name="statistics.txt",
            mime="text/plain"
        )

if __name__ == "__main__":
    main()
