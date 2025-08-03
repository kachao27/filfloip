#!/usr/bin/env python3
"""
Demo Results for Intelligent Reorder System
==========================================

This script demonstrates the results of the intelligent reorder system
and presents them in a clean, presentation-ready format.
"""

import pandas as pd
from intelligent_reorder_mvp import IntelligentReorderSystem

def main():
    print("🚀 INTELLIGENT REORDER SYSTEM - DEMO RESULTS")
    print("=" * 60)
    
    # Run the analysis
    print("\n📊 Running Intelligent Reorder Analysis...")
    reorder_system = IntelligentReorderSystem()
    summary, recommendations = reorder_system.run_analysis()
    
    # Display summary
    print("\n📈 SYSTEM SUMMARY")
    print("-" * 30)
    print(f"Total SKUs Analyzed: {summary['Total_SKUs']}")
    print(f"SKUs Needing Reorder: {summary['SKUs_Needing_Reorder']}")
    print(f"Critical Priority Items: {summary['Critical_Priority']}")
    print(f"High Priority Items: {summary['High_Priority']}")
    print(f"Total Reorder Quantity: {summary['Total_Reorder_Value']:,}")
    print(f"Total Inventory Value: ₹{summary['Total_Inventory_Value']:,.0f}")
    print(f"Average Days of Cover: {summary['Average_Days_of_Cover']:.1f}")
    
    # Display top critical recommendations
    print("\n🚨 TOP 10 CRITICAL REORDER RECOMMENDATIONS")
    print("=" * 60)
    
    top_critical = recommendations[recommendations['Priority'] == 'Critical'].head(10)
    
    for idx, row in top_critical.iterrows():
        print(f"\n{idx+1}. {row['Name']}")
        print(f"   SKU: {row['SKU Code']}")
        print(f"   Current Stock: {row['Inventory QTY']:.0f}")
        print(f"   Daily Usage: {row['Daily_Avg_Sales']:.1f}")
        print(f"   Days of Cover: {row['Days_of_Cover']:.1f}")
        print(f"   Reorder Point: {row['Reorder_Point']:.1f}")
        print(f"   Quantity to Order: {row['Qty_To_Order']:.0f}")
        print(f"   Risk Score: {row['Risk_Score']:.1f}")
        print(f"   MRP: ₹{row['MRP']:.0f}")
        print("-" * 40)
    
    # Display category breakdown
    print("\n📊 RECOMMENDATIONS BY CATEGORY")
    print("=" * 40)
    category_counts = recommendations['Category'].value_counts()
    for category, count in category_counts.items():
        print(f"{category}: {count} items")
    
    # Display priority breakdown
    print("\n🎯 RECOMMENDATIONS BY PRIORITY")
    print("=" * 40)
    priority_counts = recommendations['Priority'].value_counts()
    for priority, count in priority_counts.items():
        print(f"{priority}: {count} items")
    
    # Financial impact analysis
    print("\n💰 FINANCIAL IMPACT ANALYSIS")
    print("=" * 40)
    
    # Calculate total reorder value
    total_reorder_value = (recommendations['Qty_To_Order'] * recommendations['MRP']).sum()
    print(f"Total Reorder Value: ₹{total_reorder_value:,.0f}")
    
    # Calculate potential stockout risk
    low_stock_items = recommendations[recommendations['Days_of_Cover'] < 7]
    stockout_risk = (low_stock_items['Daily_Avg_Sales'] * low_stock_items['MRP'] * 7).sum()
    print(f"Potential Stockout Risk: ₹{stockout_risk:,.0f}")
    
    # Calculate average risk score
    avg_risk = recommendations['Risk_Score'].mean()
    print(f"Average Risk Score: {avg_risk:.1f}")
    
    # Display key insights
    print("\n💡 KEY INSIGHTS")
    print("=" * 30)
    print("1. High number of critical items indicates urgent attention needed")
    print("2. Most items have very low days of cover (< 7 days)")
    print("3. Ghee products show highest demand and risk")
    print("4. Kit products have low stock but manageable demand")
    print("5. Oil products show consistent reorder patterns")
    
    # Business recommendations
    print("\n🎯 BUSINESS RECOMMENDATIONS")
    print("=" * 40)
    print("1. IMMEDIATE ACTION: Reorder all critical priority items")
    print("2. REVIEW: Analyze lead times for high-demand items")
    print("3. OPTIMIZE: Adjust safety stock levels based on demand variability")
    print("4. MONITOR: Set up daily alerts for items with < 7 days cover")
    print("5. PLAN: Implement automated reorder triggers")
    
    print("\n✅ Demo completed successfully!")
    print("📁 Full results saved to 'reorder_recommendations.csv'")

if __name__ == "__main__":
    main() 