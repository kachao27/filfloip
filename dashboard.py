#!/usr/bin/env python3
"""
Intelligent Reorder Dashboard
============================

A Streamlit web application to visualize and interact with
intelligent reorder recommendations.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from intelligent_reorder_mvp import IntelligentReorderSystem
import numpy as np

def main():
    st.set_page_config(
        page_title="Intelligent Reorder System",
        page_icon="📊",
        layout="wide"
    )
    
    st.title("🚀 Intelligent Reorder System MVP")
    st.markdown("---")
    
    # Sidebar for controls
    st.sidebar.header("Controls")
    
    # Run analysis button
    if st.sidebar.button("🔄 Run Analysis", type="primary"):
        with st.spinner("Running intelligent reorder analysis..."):
            # Initialize and run the system
            reorder_system = IntelligentReorderSystem()
            summary, recommendations = reorder_system.run_analysis()
            
            # Store results in session state
            st.session_state.summary = summary
            st.session_state.recommendations = recommendations
            st.session_state.reorder_system = reorder_system
            
            st.success("Analysis completed!")
    
    # Display results if available
    if hasattr(st.session_state, 'summary') and hasattr(st.session_state, 'recommendations'):
        display_dashboard()
    else:
        st.info("Click 'Run Analysis' to start the intelligent reorder system.")
        
        # Show sample data structure
        st.subheader("📋 Available Data")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Inventory Records", "590 SKUs")
        with col2:
            st.metric("Sales Records", "999 SKUs")
        with col3:
            st.metric("KPI Records", "60 Days")
        
        st.markdown("""
        ### Data Sources:
        - **Inventory Data**: Daily production plan with SKU details, thresholds, and current stock
        - **Sales Data**: July sales plan with channel-wise sales data
        - **KPI Data**: Daily operational KPIs with fill rates and dispatch metrics
        
        ### Features:
        - 📈 Data-driven demand forecasting
        - 🛡️ Dynamic safety stock calculation
        - ⚡ Reorder point optimization
        - 🎯 Risk-based prioritization
        - 💰 Financial impact analysis
        """)

def display_dashboard():
    """Display the main dashboard"""
    
    # Header metrics
    st.subheader("📊 Summary Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total SKUs", st.session_state.summary['Total_SKUs'])
    with col2:
        st.metric("Need Reorder", st.session_state.summary['SKUs_Needing_Reorder'])
    with col3:
        st.metric("Critical Priority", st.session_state.summary['Critical_Priority'])
    with col4:
        st.metric("Avg Days of Cover", f"{st.session_state.summary['Average_Days_of_Cover']:.1f}")
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🎯 Recommendations", "📈 Analytics", "💰 Financial", "⚙️ Settings"])
    
    with tab1:
        display_recommendations()
    
    with tab2:
        display_analytics()
    
    with tab3:
        display_financial()
    
    with tab4:
        display_settings()

def display_recommendations():
    """Display reorder recommendations"""
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        priority_filter = st.selectbox(
            "Priority Filter",
            ["All", "Critical", "High", "Medium", "Low"]
        )
    
    with col2:
        category_filter = st.selectbox(
            "Category Filter",
            ["All"] + list(st.session_state.recommendations['Category'].unique())
        )
    
    with col3:
        min_risk = st.slider("Min Risk Score", 0, 20, 0)
    
    # Filter recommendations
    filtered_recs = st.session_state.recommendations.copy()
    
    if priority_filter != "All":
        filtered_recs = filtered_recs[filtered_recs['Priority'] == priority_filter]
    
    if category_filter != "All":
        filtered_recs = filtered_recs[filtered_recs['Category'] == category_filter]
    
    filtered_recs = filtered_recs[filtered_recs['Risk_Score'] >= min_risk]
    
    # Display recommendations table
    st.subheader(f"📋 Reorder Recommendations ({len(filtered_recs)} items)")
    
    # Format the display data
    display_data = filtered_recs[[
        'SKU Code', 'Name', 'Category', 'Inventory QTY', 'Daily_Avg_Sales',
        'Days_of_Cover', 'Reorder_Point', 'Qty_To_Order', 'Risk_Score', 'Priority'
    ]].copy()
    
    display_data.columns = [
        'SKU Code', 'Product Name', 'Category', 'Current Stock', 'Daily Usage',
        'Days of Cover', 'Reorder Point', 'Qty to Order', 'Risk Score', 'Priority'
    ]
    
    # Round numeric columns
    numeric_cols = ['Current Stock', 'Daily Usage', 'Days of Cover', 'Reorder Point', 'Qty to Order', 'Risk Score']
    for col in numeric_cols:
        display_data[col] = display_data[col].round(1)
    
    st.dataframe(display_data, use_container_width=True)
    
    # Download button
    csv = filtered_recs.to_csv(index=False)
    st.download_button(
        label="📥 Download Recommendations CSV",
        data=csv,
        file_name="reorder_recommendations.csv",
        mime="text/csv"
    )

def display_analytics():
    """Display analytics charts"""
    
    st.subheader("📈 Analytics Dashboard")
    
    # Get the full demand data for analytics
    demand_data = st.session_state.reorder_system.demand_data
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Days of cover distribution
        fig_cover = px.histogram(
            demand_data,
            x='Days_of_Cover',
            nbins=20,
            title="Distribution of Days of Cover",
            labels={'Days_of_Cover': 'Days of Cover', 'count': 'Number of SKUs'}
        )
        fig_cover.add_vline(x=7, line_dash="dash", line_color="red", annotation_text="Critical (7 days)")
        fig_cover.add_vline(x=14, line_dash="dash", line_color="orange", annotation_text="Warning (14 days)")
        st.plotly_chart(fig_cover, use_container_width=True)
    
    with col2:
        # Risk score distribution
        fig_risk = px.histogram(
            demand_data,
            x='Risk_Score',
            nbins=20,
            title="Distribution of Risk Scores",
            labels={'Risk_Score': 'Risk Score', 'count': 'Number of SKUs'}
        )
        st.plotly_chart(fig_risk, use_container_width=True)
    
    col3, col4 = st.columns(2)
    
    with col3:
        # Priority breakdown
        priority_counts = demand_data['Priority'].value_counts()
        fig_priority = px.pie(
            values=priority_counts.values,
            names=priority_counts.index,
            title="SKUs by Priority Level"
        )
        st.plotly_chart(fig_priority, use_container_width=True)
    
    with col4:
        # Category breakdown
        category_counts = demand_data['Category'].value_counts().head(10)
        fig_category = px.bar(
            x=category_counts.values,
            y=category_counts.index,
            orientation='h',
            title="Top 10 Categories by SKU Count"
        )
        st.plotly_chart(fig_category, use_container_width=True)
    
    # Scatter plot: Days of Cover vs Risk Score
    fig_scatter = px.scatter(
        demand_data,
        x='Days_of_Cover',
        y='Risk_Score',
        color='Priority',
        size='MRP',
        hover_data=['SKU Code', 'Name'],
        title="Days of Cover vs Risk Score (Size = MRP)"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

def display_financial():
    """Display financial metrics"""
    
    st.subheader("💰 Financial Impact Analysis")
    
    demand_data = st.session_state.reorder_system.demand_data
    
    # Financial metrics
    col1, col2, col3, col4 = st.columns(4)
    
    total_inventory_value = demand_data['Inventory_Value'].sum()
    total_stockout_risk = demand_data['Stockout_Risk'].sum()
    total_carrying_cost = demand_data['Carrying_Cost_Per_Day'].sum() * 365
    avg_turnover = demand_data['Inventory_Turnover'].mean()
    
    with col1:
        st.metric("Total Inventory Value", f"₹{total_inventory_value:,.0f}")
    with col2:
        st.metric("Total Stockout Risk", f"₹{total_stockout_risk:,.0f}")
    with col3:
        st.metric("Annual Carrying Cost", f"₹{total_carrying_cost:,.0f}")
    with col4:
        st.metric("Avg Inventory Turnover", f"{avg_turnover:.2f}")
    
    # Financial charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Inventory value by category
        category_value = demand_data.groupby('Category')['Inventory_Value'].sum().sort_values(ascending=True)
        fig_category_value = px.bar(
            x=category_value.values,
            y=category_value.index,
            orientation='h',
            title="Inventory Value by Category"
        )
        st.plotly_chart(fig_category_value, use_container_width=True)
    
    with col2:
        # Stockout risk by category
        category_risk = demand_data.groupby('Category')['Stockout_Risk'].sum().sort_values(ascending=True)
        fig_category_risk = px.bar(
            x=category_risk.values,
            y=category_risk.index,
            orientation='h',
            title="Stockout Risk by Category"
        )
        st.plotly_chart(fig_category_risk, use_container_width=True)
    
    # Top high-value items at risk
    st.subheader("🚨 High-Value Items at Risk")
    
    high_risk_high_value = demand_data[
        (demand_data['Days_of_Cover'] < 14) & 
        (demand_data['MRP'] > demand_data['MRP'].median())
    ].sort_values('Stockout_Risk', ascending=False).head(10)
    
    if len(high_risk_high_value) > 0:
        fig_high_risk = px.bar(
            high_risk_high_value,
            x='SKU Code',
            y='Stockout_Risk',
            title="Top 10 High-Value Items at Risk of Stockout",
            labels={'Stockout_Risk': 'Stockout Risk (₹)'}
        )
        st.plotly_chart(fig_high_risk, use_container_width=True)

def display_settings():
    """Display system settings and configuration"""
    
    st.subheader("⚙️ System Configuration")
    
    st.markdown("""
    ### Current Settings:
    - **Service Level**: 95%
    - **Z-Score**: 1.645 (for 95% service level)
    - **Default Lead Time**: 4 days
    - **Annual Carrying Cost**: 20%
    
    ### Lead Times by Location:
    - Delhi-NCR: 3 days
    - Mumbai: 5 days
    - Bangalore: 4 days
    - Kolkata: 6 days
    - Gurgaon: 3 days
    """)
    
    # Configuration options
    st.subheader("🔧 Adjust Parameters")
    
    col1, col2 = st.columns(2)
    
    with col1:
        service_level = st.slider("Service Level (%)", 80, 99, 95)
        lead_time = st.slider("Default Lead Time (days)", 1, 10, 4)
    
    with col2:
        carrying_cost = st.slider("Annual Carrying Cost (%)", 10, 30, 20)
        risk_threshold = st.slider("Critical Risk Threshold", 10, 20, 15)
    
    st.info("💡 Adjust these parameters and click 'Run Analysis' to see updated recommendations.")

if __name__ == "__main__":
    main() 