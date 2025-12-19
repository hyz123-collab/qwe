import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 设置页面标题和配置
st.set_page_config(
    page_title='企业数字化转型指数查询系统',
    page_icon='📊',
    layout='wide'
)

# 设置页面标题
st.title('企业数字化转型指数查询系统')

# 读取Excel文件
excel_path = '两版合并后的年报数据_完整版.xlsx'

try:
    # 使用openpyxl引擎读取Excel文件
    df = pd.read_excel(excel_path, engine='openpyxl')
    
    # 获取股票代码列表（去重）
    if '股票代码' in df.columns:
        stock_codes = df['股票代码'].unique().tolist()
        stock_codes.sort()
    else:
        st.error('Excel文件中未找到"股票代码"列')
        stock_codes = []
    
    # 获取年份列表（去重）
    if '年份' in df.columns:
        years = df['年份'].unique().tolist()
        years.sort()
    else:
        st.error('Excel文件中未找到"年份"列')
        years = []
    
    # 只有当股票代码和年份数据都存在时，才显示查询面板和图表
    if stock_codes and years:
        # 创建左侧查询面板
        st.sidebar.header('🔍 查询条件')
        
        # 股票代码搜索功能
        search_query = st.sidebar.text_input('搜索股票代码:')
        
        # 过滤股票代码列表
        filtered_stock_codes = [code for code in stock_codes if search_query.lower() in str(code).lower()]
        
        # 确保过滤后的股票代码列表不为空
        if filtered_stock_codes:
            # 股票代码选择器
            selected_code = st.sidebar.selectbox('请选择股票代码:', filtered_stock_codes)
            
            # 年份选择器（支持多选）
            selected_years = st.sidebar.multiselect('请选择年份:', years, default=years[:3])
            
            # 数据筛选
            filtered_data = df[(df['股票代码'] == selected_code) & (df['年份'].isin(selected_years))]
            
            # 按年份排序
            filtered_data = filtered_data.sort_values('年份')
            
            # 创建右侧内容区域
            col1, col2 = st.columns(2)
            
            with col1:
                # 1. 数据概览
                st.subheader('📋 数据概览')
                st.write('数据基本信息:')
                st.write(df.info())
                
                st.write('数据预览:')
                st.write(df.head())
                
                # 2. 数字化转型指数分布
                st.subheader('📊 数字化转型指数分布')
                if '数字化转型指数' in df.columns:
                    fig, ax = plt.subplots(figsize=(10, 6))
                    sns.histplot(df['数字化转型指数'], kde=True, ax=ax)
                    ax.set_title('数字化转型指数分布', fontsize=14)
                    ax.set_xlabel('数字化转型指数', fontsize=12)
                    ax.set_ylabel('频数', fontsize=12)
                    st.pyplot(fig)
                else:
                    st.error('数据中未找到"数字化转型指数"列')
            
            with col2:
                # 3. 数字化转型指数详细统计
                st.subheader('📈 数字化转型指数详细统计')
                if '数字化转型指数' in df.columns:
                    st.write(df['数字化转型指数'].describe())
                else:
                    st.error('数据中未找到"数字化转型指数"列')
                
                # 4. 数据可视化 - 历史指数折线图
                st.subheader('📉 历史指数趋势图')
                if '数字化转型指数' in filtered_data.columns:
                    fig, ax = plt.subplots(figsize=(10, 6))
                    ax.plot(filtered_data['年份'], filtered_data['数字化转型指数'], marker='o', linestyle='-', linewidth=2, markersize=8, color='#1f77b4')
                    
                    # 设置图表标题和标签
                    ax.set_title(f'{selected_code} 数字化转型指数趋势', fontsize=14)
                    ax.set_xlabel('年份', fontsize=12)
                    ax.set_ylabel('数字化转型指数', fontsize=12)
                    
                    # 添加网格线
                    ax.grid(True, alpha=0.3)
                    
                    # 设置坐标轴刻度
                    plt.xticks(filtered_data['年份'], rotation=45)
                    
                    # 显示图表
                    st.pyplot(fig)
                else:
                    st.error('筛选后的数据中未找到"数字化转型指数"列')
            
            # 5. 详细数据表格
            st.subheader('📊 详细数据')
            st.write(f'股票代码 {selected_code} 的数字化转型指数数据:')
            st.write(filtered_data)
        else:
            st.sidebar.warning('没有找到匹配的股票代码')
    
    # 生成APP链接
    st.subheader('🔗 应用链接')
    app_url = "http://localhost:8501"
    st.markdown(f"[点击访问应用程序]({app_url})")
    
except Exception as e:
    st.error(f'读取文件时出错: {str(e)}')
    st.write('请确保Excel文件路径正确，并且文件格式符合要求。')