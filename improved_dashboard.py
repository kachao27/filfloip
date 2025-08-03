import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from intelligent_reorder_mvp import IntelligentReorderSystem
import numpy as np
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Intelligent Reorder System",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Enhanced Custom CSS for modern UI
st.markdown("""
<style>
    /* Modern Color Scheme */
    :root {
        --primary-color: #1f77b4;
        --secondary-color: #ff7f0e;
        --success-color: #2ca02c;
        --danger-color: #d62728;
        --warning-color: #ff7f0e;
        --info-color: #17a2b8;
        --light-bg: #f8f9fa;
        --dark-bg: #2c3e50;
        --card-bg: #ffffff;
        --text-primary: #2c3e50;
        --text-secondary: #6c757d;
        --border-color: #e9ecef;
    }

    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }

    /* Header Styling */
    .header-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    .header-title {
        text-align: center;
        color: #2c3e50;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        background: linear-gradient(45deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }

    .header-subtitle {
        text-align: center;
        color: #6c757d;
        font-size: 1.1rem;
        margin-bottom: 0;
    }

    /* Enhanced Metric Cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 0.5rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        position: relative;
        overflow: hidden;
    }

    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(45deg, #667eea, #764ba2);
    }

    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.15);
    }

    .metric-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }

    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #2c3e50;
        margin-bottom: 0.25rem;
    }

    .metric-label {
        font-size: 0.9rem;
        color: #6c757d;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Enhanced Alert Banner */
    .alert-banner {
        background: linear-gradient(45deg, #ff6b6b, #ee5a24);
        color: white;
        padding: 1rem 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(255, 107, 107, 0.3);
        border: none;
        display: flex;
        align-items: center;
        gap: 1rem;
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0% { box-shadow: 0 4px 20px rgba(255, 107, 107, 0.3); }
        50% { box-shadow: 0 4px 30px rgba(255, 107, 107, 0.5); }
        100% { box-shadow: 0 4px 20px rgba(255, 107, 107, 0.3); }
    }

    .alert-icon {
        font-size: 1.5rem;
    }

    /* Enhanced Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 8px;
        backdrop-filter: blur(10px);
    }

    .stTabs [data-baseweb="tab"] {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        color: #2c3e50;
        font-weight: 600;
        padding: 12px 24px;
        transition: all 0.3s ease;
    }

    .stTabs [aria-selected="true"] {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }

    /* Enhanced Content Cards */
    .content-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        position: relative;
        overflow: hidden;
    }

    .content-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(45deg, #667eea, #764ba2);
    }

    .section-title {
        color: #2c3e50;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    /* Enhanced Data Table Styling */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    }

    /* Enhanced Filter Styling */
    .filter-container {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
    }

    /* Enhanced Chart Styling */
    .chart-container {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
    }

    /* Enhanced Button Styling */
    .stButton > button {
        background: linear-gradient(45deg, #667eea, #764ba2);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }

    /* Enhanced Selectbox Styling */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    /* Enhanced Slider Styling */
    .stSlider > div > div > div > div {
        background: linear-gradient(45deg, #667eea, #764ba2);
    }

    /* Enhanced Success Message */
    .success-message {
        background: linear-gradient(45deg, #2ca02c, #28a745);
        color: white;
        padding: 1rem 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(44, 160, 44, 0.3);
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    /* Enhanced Loading Animation */
    .loading-container {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 2rem;
    }

    /* Enhanced Responsive Design */
    @media (max-width: 768px) {
        .header-title {
            font-size: 2rem;
        }
        
        .metric-card {
            padding: 1rem;
        }
        
        .metric-value {
            font-size: 1.5rem;
        }
    }

    /* Enhanced Status Indicators */
    .status-critical {
        background: linear-gradient(45deg, #ff6b6b, #ee5a24);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    .status-high {
        background: linear-gradient(45deg, #ff7f0e, #ff9500);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    .status-medium {
        background: linear-gradient(45deg, #2ca02c, #28a745);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    .status-low {
        background: linear-gradient(45deg, #9467bd, #8e44ad);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }

    /* Enhanced Progress Bars */
    .progress-container {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 0.5rem;
        margin: 0.5rem 0;
    }

    .progress-bar {
        background: linear-gradient(45deg, #667eea, #764ba2);
        height: 8px;
        border-radius: 5px;
        transition: width 0.3s ease;
    }

    /* Enhanced Tooltips */
    .tooltip {
        position: relative;
        display: inline-block;
    }

    .tooltip .tooltiptext {
        visibility: hidden;
        width: 200px;
        background-color: #2c3e50;
        color: white;
        text-align: center;
        border-radius: 6px;
        padding: 5px;
        position: absolute;
        z-index: 1;
        bottom: 125%;
        left: 50%;
        margin-left: -100px;
        opacity: 0;
        transition: opacity 0.3s;
    }

    .tooltip:hover .tooltiptext {
        visibility: visible;
        opacity: 1;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False
    st.session_state.reorder_system = None
    st.session_state.recommendations = None

def load_data():
    """Load and process data"""
    if not st.session_state.data_loaded:
        with st.spinner("🔄 Loading intelligent reorder analysis..."):
            try:
                # Initialize the reorder system
                reorder_system = IntelligentReorderSystem()
                
                # Generate recommendations
                recommendations = reorder_system.generate_report()
                
                # Store in session state
                st.session_state.reorder_system = reorder_system
                st.session_state.recommendations = recommendations
                st.session_state.data_loaded = True
                
                st.success("✅ Data loaded successfully!")
                
            except Exception as e:
                st.error(f"❌ Error loading data: {str(e)}")
                return None, None
    
    return st.session_state.reorder_system, st.session_state.recommendations

def main():
    # Enhanced Header
    st.markdown("""
    <div class="header-container">
        <h1 class="header-title">🚀 Intelligent Reorder System</h1>
        <p class="header-subtitle">AI-powered inventory optimization with data-driven recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Load data
    reorder_system, recommendations = load_data()
    
    if reorder_system is None or recommendations is None:
        st.error("Failed to load data. Please check your data files.")
        return
    
    # Calculate key metrics
    total_skus = len(recommendations)
    need_reorder = len(recommendations[recommendations['Qty_To_Order'] > 0])
    critical_items = len(recommendations[recommendations['Priority'] == 'Critical'])
    total_value = recommendations['Reorder_Value'].sum() / 1000000  # Convert to millions
    
    # Enhanced metrics display
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">📦</div>
            <div class="metric-value">{total_skus:,}</div>
            <div class="metric-label">Total SKUs</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">🔄</div>
            <div class="metric-value">{need_reorder:,}</div>
            <div class="metric-label">Need Reorder</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">🚨</div>
            <div class="metric-value">{critical_items:,}</div>
            <div class="metric-label">Critical</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">💰</div>
            <div class="metric-value">₹{total_value:.1f}M</div>
            <div class="metric-label">Total Value</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Enhanced alert banner for critical items
    if critical_items > 0:
        st.markdown(f"""
        <div class="alert-banner">
            <span class="alert-icon">⚠️</span>
            <strong>URGENT ACTION REQUIRED:</strong> {critical_items} items are critically low on stock and need immediate reordering!
        </div>
        """, unsafe_allow_html=True)
    
    # Enhanced navigation tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Dashboard", 
        "📋 SKU Recommendations", 
        "📍 Location View", 
        "💰 Financial", 
        "📥 Download"
    ])
    
    with tab1:
        dashboard_analytics(recommendations)
    
    with tab2:
        sku_recommendations(recommendations)
    
    with tab3:
        location_view(recommendations)
    
    with tab4:
        financial_analysis(recommendations)
    
    with tab5:
        download_section(recommendations)

def dashboard_analytics(recommendations):
    """Enhanced dashboard analytics and visualizations"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">📊 Dashboard Analytics</h2>', unsafe_allow_html=True)
    
    # Enhanced summary metrics with progress bars
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("📈 Days of Cover Distribution")
        
        # Enhanced days of cover distribution
        fig = px.histogram(
            recommendations, 
            x='Days_of_Cover', 
            nbins=20,
            color_discrete_sequence=['#667eea'],
            title="Distribution of Days of Cover"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🎯 Risk Score Distribution")
        
        # Enhanced risk score distribution
        fig = px.histogram(
            recommendations, 
            x='Risk_Score', 
            nbins=20,
            color_discrete_sequence=['#ff7f0e'],
            title="Distribution of Risk Scores"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhanced breakdown charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🏷️ Priority Breakdown")
        
        priority_counts = recommendations['Priority'].value_counts()
        fig = px.pie(
            values=priority_counts.values,
            names=priority_counts.index,
            color_discrete_sequence=px.colors.qualitative.Set3,
            title="Priority Distribution"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("📦 Category Breakdown")
        
        category_counts = recommendations['Category'].value_counts()
        fig = px.pie(
            values=category_counts.values,
            names=category_counts.index,
            color_discrete_sequence=px.colors.qualitative.Pastel,
            title="Category Distribution"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def sku_recommendations(recommendations):
    """Enhanced SKU recommendations with filtering"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">📋 SKU Recommendations</h2>', unsafe_allow_html=True)
    
    # Enhanced filters
    st.markdown('<div class="filter-container">', unsafe_allow_html=True)
    st.subheader("🔍 Advanced Filters")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        priority_filter = st.multiselect(
            "Priority",
            options=recommendations['Priority'].unique(),
            default=recommendations['Priority'].unique()
        )
    
    with col2:
        category_filter = st.multiselect(
            "Category",
            options=recommendations['Category'].unique(),
            default=recommendations['Category'].unique()
        )
    
    with col3:
        risk_score_range = st.slider(
            "Risk Score Range",
            min_value=float(recommendations['Risk_Score'].min()),
            max_value=float(recommendations['Risk_Score'].max()),
            value=(float(recommendations['Risk_Score'].min()), float(recommendations['Risk_Score'].max()))
    
    with col4:
        days_cover_range = st.slider(
            "Days of Cover Range",
            min_value=float(recommendations['Days_of_Cover'].min()),
            max_value=float(recommendations['Days_of_Cover'].max()),
            value=(float(recommendations['Days_of_Cover'].min()), float(recommendations['Days_of_Cover'].max()))
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Apply filters
    filtered_data = recommendations[
        (recommendations['Priority'].isin(priority_filter)) &
        (recommendations['Category'].isin(category_filter)) &
        (recommendations['Risk_Score'] >= risk_score_range[0]) &
        (recommendations['Risk_Score'] <= risk_score_range[1]) &
        (recommendations['Days_of_Cover'] >= days_cover_range[0]) &
        (recommendations['Days_of_Cover'] <= days_cover_range[1])
    ]
    
    # Enhanced results display
    st.markdown(f"**📊 Showing {len(filtered_data)} of {len(recommendations)} SKUs**")
    
    # Enhanced color coding
    def color_priority(val):
        if val == 'Critical':
            return 'background-color: #ffebee; color: #c62828; font-weight: bold;'
        elif val == 'High':
            return 'background-color: #fff3e0; color: #ef6c00; font-weight: bold;'
        elif val == 'Medium':
            return 'background-color: #e8f5e8; color: #2e7d32; font-weight: bold;'
        else:
            return 'background-color: #f3e5f5; color: #6a1b9a; font-weight: bold;'
    
    # Display table with enhanced styling
    display_columns = [
        'SKU_Code', 'SKU_Name', 'Category', 'Priority', 'On_Hand_Qty',
        'Avg_Daily_Usage', 'Days_of_Cover', 'Reorder_Point', 'Qty_To_Order',
        'Reorder_Value', 'Risk_Score'
    ]
    
    styled_data = filtered_data[display_columns].style.applymap(
        color_priority, subset=['Priority']
    ).format({
        'Reorder_Value': '₹{:,.0f}',
        'Risk_Score': '{:.2f}',
        'Days_of_Cover': '{:.1f}',
        'Avg_Daily_Usage': '{:.2f}'
    })
    
    st.dataframe(styled_data, use_container_width=True, height=400)
    
    st.markdown('</div>', unsafe_allow_html=True)

def location_view(recommendations):
    """Enhanced location-wise analysis"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">📍 Location View</h2>', unsafe_allow_html=True)
    
    # Enhanced location selection
    locations = recommendations['Location'].unique()
    selected_location = st.selectbox("Select Location", ['All Locations'] + list(locations))
    
    if selected_location == 'All Locations':
        location_data = recommendations
    else:
        location_data = recommendations[recommendations['Location'] == selected_location]
    
    # Enhanced location metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total SKUs", len(location_data))
    
    with col2:
        st.metric("Need Reorder", len(location_data[location_data['Qty_To_Order'] > 0]))
    
    with col3:
        st.metric("Critical Items", len(location_data[location_data['Priority'] == 'Critical']))
    
    with col4:
        total_value = location_data['Reorder_Value'].sum() / 1000000
        st.metric("Total Value (₹M)", f"₹{total_value:.1f}M")
    
    # Enhanced location-specific charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("📊 Category Breakdown by Location")
        
        category_location = location_data.groupby('Category').size().reset_index(name='count')
        fig = px.bar(
            category_location,
            x='Category',
            y='count',
            color_discrete_sequence=['#667eea'],
            title=f"SKU Count by Category - {selected_location}"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("💰 Value Distribution by Category")
        
        value_by_category = location_data.groupby('Category')['Reorder_Value'].sum().reset_index()
        fig = px.pie(
            value_by_category,
            values='Reorder_Value',
            names='Category',
            color_discrete_sequence=px.colors.qualitative.Set3,
            title=f"Value Distribution - {selected_location}"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhanced location recommendations table
    st.subheader("📋 Recommendations for Selected Location")
    
    display_columns = [
        'SKU_Code', 'SKU_Name', 'Category', 'Priority', 'On_Hand_Qty',
        'Days_of_Cover', 'Qty_To_Order', 'Reorder_Value', 'Risk_Score'
    ]
    
    styled_location_data = location_data[display_columns].style.applymap(
        lambda x: 'background-color: #ffebee; color: #c62828; font-weight: bold;' if x == 'Critical' else
                  'background-color: #fff3e0; color: #ef6c00; font-weight: bold;' if x == 'High' else
                  'background-color: #e8f5e8; color: #2e7d32; font-weight: bold;' if x == 'Medium' else
                  'background-color: #f3e5f5; color: #6a1b9a; font-weight: bold;',
        subset=['Priority']
    ).format({
        'Reorder_Value': '₹{:,.0f}',
        'Risk_Score': '{:.2f}',
        'Days_of_Cover': '{:.1f}'
    })
    
    st.dataframe(styled_location_data, use_container_width=True, height=300)
    
    st.markdown('</div>', unsafe_allow_html=True)

def financial_analysis(recommendations):
    """Enhanced financial analysis and metrics"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">💰 Financial Analysis</h2>', unsafe_allow_html=True)
    
    # Enhanced financial metrics
    total_inventory_value = recommendations['Reorder_Value'].sum()
    critical_value = recommendations[recommendations['Priority'] == 'Critical']['Reorder_Value'].sum()
    high_value = recommendations[recommendations['Priority'] == 'High']['Reorder_Value'].sum()
    avg_risk_score = recommendations['Risk_Score'].mean()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Inventory Value",
            f"₹{total_inventory_value/1000000:.1f}M",
            help="Total value of all inventory items"
        )
    
    with col2:
        st.metric(
            "Critical Items Value",
            f"₹{critical_value/1000000:.1f}M",
            help="Value of critical priority items"
        )
    
    with col3:
        st.metric(
            "High Priority Value",
            f"₹{high_value/1000000:.1f}M",
            help="Value of high priority items"
        )
    
    with col4:
        st.metric(
            "Average Risk Score",
            f"{avg_risk_score:.2f}",
            help="Average risk score across all items"
        )
    
    # Enhanced financial charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("📊 Inventory Value by Category")
        
        value_by_category = recommendations.groupby('Category')['Reorder_Value'].sum().reset_index()
        fig = px.bar(
            value_by_category,
            x='Category',
            y='Reorder_Value',
            color_discrete_sequence=['#667eea'],
            title="Inventory Value Distribution by Category"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16,
            showlegend=False,
            yaxis_title="Value (₹)"
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("⚠️ Stockout Risk by Category")
        
        risk_by_category = recommendations.groupby('Category')['Risk_Score'].mean().reset_index()
        fig = px.bar(
            risk_by_category,
            x='Category',
            y='Risk_Score',
            color_discrete_sequence=['#ff7f0e'],
            title="Average Risk Score by Category"
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16,
            showlegend=False,
            yaxis_title="Risk Score"
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhanced high-value items at risk
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.subheader("💎 High-Value Items at Risk")
    
    high_value_risk = recommendations[
        (recommendations['Reorder_Value'] > recommendations['Reorder_Value'].quantile(0.8)) &
        (recommendations['Risk_Score'] > recommendations['Risk_Score'].quantile(0.7))
    ].sort_values('Risk_Score', ascending=False).head(10)
    
    fig = px.scatter(
        high_value_risk,
        x='Risk_Score',
        y='Reorder_Value',
        size='Days_of_Cover',
        color='Priority',
        hover_data=['SKU_Name', 'Category'],
        title="High-Value Items with High Risk",
        color_discrete_map={
            'Critical': '#d62728',
            'High': '#ff7f0e',
            'Medium': '#2ca02c',
            'Low': '#9467bd'
        }
    )
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#2c3e50'),
        title_font_size=16,
        xaxis_title="Risk Score",
        yaxis_title="Reorder Value (₹)"
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhanced financial summary table
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.subheader("📋 Financial Summary by Category")
    
    financial_summary = recommendations.groupby('Category').agg({
        'Reorder_Value': ['sum', 'mean', 'count'],
        'Risk_Score': 'mean',
        'Days_of_Cover': 'mean'
    }).round(2)
    
    financial_summary.columns = ['Total_Value', 'Avg_Value', 'SKU_Count', 'Avg_Risk', 'Avg_Days_Cover']
    financial_summary = financial_summary.reset_index()
    
    styled_summary = financial_summary.style.format({
        'Total_Value': '₹{:,.0f}',
        'Avg_Value': '₹{:,.0f}',
        'Avg_Risk': '{:.2f}',
        'Avg_Days_Cover': '{:.1f}'
    })
    
    st.dataframe(styled_summary, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

def download_section(recommendations):
    """Enhanced download functionality"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">📥 Download Recommendations</h2>', unsafe_allow_html=True)
    
    # Enhanced download options
    st.subheader("🔽 Export Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("📊 Complete Recommendations")
        
        # Download complete dataset
        csv_data = recommendations.to_csv(index=False)
        st.download_button(
            label="📥 Download Complete Recommendations",
            data=csv_data,
            file_name=f"complete_reorder_recommendations_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
            help="Download all recommendations with full details"
        )
        
        st.info(f"📋 Contains {len(recommendations)} SKUs with complete analysis")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🚨 Critical Items Only")
        
        # Download critical items only
        critical_items = recommendations[recommendations['Priority'] == 'Critical']
        if len(critical_items) > 0:
            csv_critical = critical_items.to_csv(index=False)
            st.download_button(
                label="📥 Download Critical Items",
                data=csv_critical,
                file_name=f"critical_items_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                help="Download only critical priority items"
            )
            st.info(f"🚨 Contains {len(critical_items)} critical items requiring immediate action")
        else:
            st.info("✅ No critical items found")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhanced filtered downloads
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.subheader("🔍 Filtered Downloads")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Filter by priority
        priority_filter = st.multiselect(
            "Select Priorities",
            options=recommendations['Priority'].unique(),
            default=['Critical', 'High']
        )
        
        if priority_filter:
            filtered_by_priority = recommendations[recommendations['Priority'].isin(priority_filter)]
            csv_priority = filtered_by_priority.to_csv(index=False)
            st.download_button(
                label=f"📥 Download {len(filtered_by_priority)} Items by Priority",
                data=csv_priority,
                file_name=f"priority_filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
    
    with col2:
        # Filter by category
        category_filter = st.multiselect(
            "Select Categories",
            options=recommendations['Category'].unique(),
            default=recommendations['Category'].unique()[:3]
        )
        
        if category_filter:
            filtered_by_category = recommendations[recommendations['Category'].isin(category_filter)]
            csv_category = filtered_by_category.to_csv(index=False)
            st.download_button(
                label=f"📥 Download {len(filtered_by_category)} Items by Category",
                data=csv_category,
                file_name=f"category_filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Enhanced download summary
    st.markdown('<div class="success-message">', unsafe_allow_html=True)
    st.markdown("""
    <span class="alert-icon">✅</span>
    <strong>Download Summary:</strong> All export options are ready. Choose the format that best suits your needs:
    <ul>
    <li><strong>Complete Recommendations:</strong> Full dataset with all analysis</li>
    <li><strong>Critical Items:</strong> Only items requiring immediate action</li>
    <li><strong>Filtered Downloads:</strong> Custom selections by priority or category</li>
    </ul>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main() 