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

# Custom CSS for modern UI
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .metric-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 0.5rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .alert-banner {
        background: linear-gradient(45deg, #ff6b6b, #ee5a24);
        color: white;
        padding: 1rem 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(255, 107, 107, 0.3);
    }
    
    .content-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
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
                
                # Run complete analysis and get recommendations
                summary, recommendations = reorder_system.run_analysis()
                
                # Add location data for demo (since not in source data)
                np.random.seed(42)
                locations = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata']
                recommendations['Location'] = np.random.choice(locations, len(recommendations))
                recommendations['Lead_Time_Days'] = np.random.choice([3, 5, 7, 10], len(recommendations))
                
                # Rename columns to match dashboard expectations
                column_mapping = {
                    'SKU Code': 'SKU_Code',
                    'Name': 'SKU_Name',
                    'Inventory QTY': 'On_Hand_Qty', 
                    'Daily_Avg_Sales': 'Avg_Daily_Usage'
                }
                recommendations = recommendations.rename(columns=column_mapping)
                
                # Store in session state
                st.session_state.reorder_system = reorder_system
                st.session_state.recommendations = recommendations
                st.session_state.data_loaded = True
                
                st.success("✅ Data loaded successfully!")
                
            except Exception as e:
                st.error("❌ Error loading data: " + str(e))
                return None, None
    
    return st.session_state.reorder_system, st.session_state.recommendations

def main():
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: rgba(255, 255, 255, 0.95); border-radius: 20px; margin-bottom: 2rem;">
        <h1 style="color: #2c3e50; font-size: 2.5rem; margin-bottom: 0.5rem;">🚀 Intelligent Reorder System</h1>
        <p style="color: #6c757d; font-size: 1.1rem;">Data-driven inventory optimization with AI-powered recommendations</p>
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
    
    # Display metrics in modern cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">📦</div>
            <div style="font-size: 2rem; font-weight: 700; color: #2c3e50; margin-bottom: 0.25rem;">""" + str(total_skus) + """</div>
            <div style="font-size: 0.9rem; color: #6c757d; font-weight: 500; text-transform: uppercase;">Total SKUs</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">🔄</div>
            <div style="font-size: 2rem; font-weight: 700; color: #2c3e50; margin-bottom: 0.25rem;">""" + str(need_reorder) + """</div>
            <div style="font-size: 0.9rem; color: #6c757d; font-weight: 500; text-transform: uppercase;">Need Reorder</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">🚨</div>
            <div style="font-size: 2rem; font-weight: 700; color: #2c3e50; margin-bottom: 0.25rem;">""" + str(critical_items) + """</div>
            <div style="font-size: 0.9rem; color: #6c757d; font-weight: 500; text-transform: uppercase;">Critical</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">💰</div>
            <div style="font-size: 2rem; font-weight: 700; color: #2c3e50; margin-bottom: 0.25rem;">₹""" + str(round(total_value, 1)) + """M</div>
            <div style="font-size: 0.9rem; color: #6c757d; font-weight: 500; text-transform: uppercase;">Total Value</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Alert banner for critical items
    if critical_items > 0:
        st.markdown("""
        <div class="alert-banner">
            <span style="font-size: 1.5rem;">⚠️</span>
            <strong>URGENT ACTION REQUIRED:</strong> """ + str(critical_items) + """ items are critically low on stock and need immediate reordering!
        </div>
        """, unsafe_allow_html=True)
    
    # Navigation tabs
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
    """Dashboard analytics and visualizations"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #2c3e50; font-size: 1.5rem; margin-bottom: 1.5rem;">📊 Dashboard Analytics</h2>', unsafe_allow_html=True)
    
    # Summary metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Days of Cover Distribution")
        
        # Days of cover distribution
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
    
    with col2:
        st.subheader("🎯 Risk Score Distribution")
        
        # Risk score distribution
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
    
    # Breakdown charts
    col1, col2 = st.columns(2)
    
    with col1:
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
    
    with col2:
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

def sku_recommendations(recommendations):
    """SKU recommendations with filtering"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #2c3e50; font-size: 1.5rem; margin-bottom: 1.5rem;">📋 SKU Recommendations</h2>', unsafe_allow_html=True)
    
    # Filters
    st.subheader("🔍 Filters")
    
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
        )
    
    with col4:
        days_cover_range = st.slider(
            "Days of Cover Range",
            min_value=float(recommendations['Days_of_Cover'].min()),
            max_value=float(recommendations['Days_of_Cover'].max()),
            value=(float(recommendations['Days_of_Cover'].min()), float(recommendations['Days_of_Cover'].max()))
        )
    
    # Apply filters
    filtered_data = recommendations[
        (recommendations['Priority'].isin(priority_filter)) &
        (recommendations['Category'].isin(category_filter)) &
        (recommendations['Risk_Score'] >= risk_score_range[0]) &
        (recommendations['Risk_Score'] <= risk_score_range[1]) &
        (recommendations['Days_of_Cover'] >= days_cover_range[0]) &
        (recommendations['Days_of_Cover'] <= days_cover_range[1])
    ]
    
    # Display filtered results
    st.markdown("**📊 Showing " + str(len(filtered_data)) + " of " + str(len(recommendations)) + " SKUs**")
    
    # Display table
    display_columns = [
        'SKU_Code', 'SKU_Name', 'Category', 'Priority', 'On_Hand_Qty',
        'Avg_Daily_Usage', 'Days_of_Cover', 'Reorder_Point', 'Qty_To_Order',
        'Reorder_Value', 'Risk_Score'
    ]
    
    styled_data = filtered_data[display_columns].style.format({
        'Reorder_Value': '₹{:,.0f}',
        'Risk_Score': '{:.2f}',
        'Days_of_Cover': '{:.1f}',
        'Avg_Daily_Usage': '{:.2f}'
    })
    
    st.dataframe(styled_data, use_container_width=True, height=400)
    
    st.markdown('</div>', unsafe_allow_html=True)

def location_view(recommendations):
    """Location-wise analysis"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #2c3e50; font-size: 1.5rem; margin-bottom: 1.5rem;">📍 Location View</h2>', unsafe_allow_html=True)
    
    # Location selection
    locations = recommendations['Location'].unique()
    selected_location = st.selectbox("Select Location", ['All Locations'] + list(locations))
    
    if selected_location == 'All Locations':
        location_data = recommendations
    else:
        location_data = recommendations[recommendations['Location'] == selected_location]
    
    # Location metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total SKUs", len(location_data))
    
    with col2:
        st.metric("Need Reorder", len(location_data[location_data['Qty_To_Order'] > 0]))
    
    with col3:
        st.metric("Critical Items", len(location_data[location_data['Priority'] == 'Critical']))
    
    with col4:
        total_value = location_data['Reorder_Value'].sum() / 1000000
        st.metric("Total Value (₹M)", "₹" + str(round(total_value, 1)) + "M")
    
    # Location-specific charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Category Breakdown by Location")
        
        category_location = location_data.groupby('Category').size().reset_index(name='count')
        fig = px.bar(
            category_location,
            x='Category',
            y='count',
            color_discrete_sequence=['#667eea'],
            title="SKU Count by Category - " + selected_location
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("💰 Value Distribution by Category")
        
        value_by_category = location_data.groupby('Category')['Reorder_Value'].sum().reset_index()
        fig = px.pie(
            value_by_category,
            values='Reorder_Value',
            names='Category',
            color_discrete_sequence=px.colors.qualitative.Set3,
            title="Value Distribution - " + selected_location
        )
        fig.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#2c3e50'),
            title_font_size=16
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Location recommendations table
    st.subheader("📋 Recommendations for Selected Location")
    
    display_columns = [
        'SKU_Code', 'SKU_Name', 'Category', 'Priority', 'On_Hand_Qty',
        'Days_of_Cover', 'Qty_To_Order', 'Reorder_Value', 'Risk_Score'
    ]
    
    styled_location_data = location_data[display_columns].style.format({
        'Reorder_Value': '₹{:,.0f}',
        'Risk_Score': '{:.2f}',
        'Days_of_Cover': '{:.1f}'
    })
    
    st.dataframe(styled_location_data, use_container_width=True, height=300)
    
    st.markdown('</div>', unsafe_allow_html=True)

def financial_analysis(recommendations):
    """Financial analysis and metrics"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #2c3e50; font-size: 1.5rem; margin-bottom: 1.5rem;">💰 Financial Analysis</h2>', unsafe_allow_html=True)
    
    # Financial metrics
    total_inventory_value = recommendations['Reorder_Value'].sum()
    critical_value = recommendations[recommendations['Priority'] == 'Critical']['Reorder_Value'].sum()
    high_value = recommendations[recommendations['Priority'] == 'High']['Reorder_Value'].sum()
    avg_risk_score = recommendations['Risk_Score'].mean()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Total Inventory Value",
            "₹" + str(round(total_inventory_value/1000000, 1)) + "M",
            help="Total value of all inventory items"
        )
    
    with col2:
        st.metric(
            "Critical Items Value",
            "₹" + str(round(critical_value/1000000, 1)) + "M",
            help="Value of critical priority items"
        )
    
    with col3:
        st.metric(
            "High Priority Value",
            "₹" + str(round(high_value/1000000, 1)) + "M",
            help="Value of high priority items"
        )
    
    with col4:
        st.metric(
            "Average Risk Score",
            str(round(avg_risk_score, 2)),
            help="Average risk score across all items"
        )
    
    # Financial charts
    col1, col2 = st.columns(2)
    
    with col1:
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
    
    with col2:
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
    
    # High-value items at risk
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
    
    # Financial summary table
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

def download_section(recommendations):
    """Download functionality"""
    st.markdown('<div class="content-card">', unsafe_allow_html=True)
    st.markdown('<h2 style="color: #2c3e50; font-size: 1.5rem; margin-bottom: 1.5rem;">📥 Download Recommendations</h2>', unsafe_allow_html=True)
    
    # Download options
    st.subheader("🔽 Export Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Complete Recommendations")
        
        # Download complete dataset
        csv_data = recommendations.to_csv(index=False)
        st.download_button(
            label="📥 Download Complete Recommendations",
            data=csv_data,
            file_name="complete_reorder_recommendations_" + datetime.now().strftime('%Y%m%d_%H%M%S') + ".csv",
            mime="text/csv",
            help="Download all recommendations with full details"
        )
        
        st.info("📋 Contains " + str(len(recommendations)) + " SKUs with complete analysis")
    
    with col2:
        st.subheader("🚨 Critical Items Only")
        
        # Download critical items only
        critical_items = recommendations[recommendations['Priority'] == 'Critical']
        if len(critical_items) > 0:
            csv_critical = critical_items.to_csv(index=False)
            st.download_button(
                label="📥 Download Critical Items",
                data=csv_critical,
                file_name="critical_items_" + datetime.now().strftime('%Y%m%d_%H%M%S') + ".csv",
                mime="text/csv",
                help="Download only critical priority items"
            )
            st.info("🚨 Contains " + str(len(critical_items)) + " critical items requiring immediate action")
        else:
            st.info("✅ No critical items found")
    
    # Filtered downloads
    st.subheader("🔍 Filtered Downloads")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Filter by priority
        available_priorities = list(recommendations['Priority'].unique())
        default_priorities = [p for p in ['Critical', 'High'] if p in available_priorities]
        if not default_priorities:
            default_priorities = available_priorities[:2] if len(available_priorities) >= 2 else available_priorities
        
        priority_filter = st.multiselect(
            "Select Priorities",
            options=available_priorities,
            default=default_priorities
        )
        
        if priority_filter:
            filtered_by_priority = recommendations[recommendations['Priority'].isin(priority_filter)]
            csv_priority = filtered_by_priority.to_csv(index=False)
            st.download_button(
                label="📥 Download " + str(len(filtered_by_priority)) + " Items by Priority",
                data=csv_priority,
                file_name="priority_filtered_" + datetime.now().strftime('%Y%m%d_%H%M%S') + ".csv",
                mime="text/csv"
            )
    
    with col2:
        # Filter by category
        available_categories = list(recommendations['Category'].unique())
        default_categories = available_categories[:3] if len(available_categories) >= 3 else available_categories
        
        category_filter = st.multiselect(
            "Select Categories",
            options=available_categories,
            default=default_categories
        )
        
        if category_filter:
            filtered_by_category = recommendations[recommendations['Category'].isin(category_filter)]
            csv_category = filtered_by_category.to_csv(index=False)
            st.download_button(
                label="📥 Download " + str(len(filtered_by_category)) + " Items by Category",
                data=csv_category,
                file_name="category_filtered_" + datetime.now().strftime('%Y%m%d_%H%M%S') + ".csv",
                mime="text/csv"
            )
    
    # Download summary
    st.success("✅ All export options are ready. Choose the format that best suits your needs!")
    
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
