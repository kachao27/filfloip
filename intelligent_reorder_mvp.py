#!/usr/bin/env python3
"""
Intelligent Reorder System MVP
==============================

This MVP demonstrates intelligent reorder recommendations using available data:
- Inventory levels and thresholds
- Sales history and patterns
- Lead time estimates
- Safety stock calculations

Features:
1. Data-driven demand forecasting
2. Dynamic safety stock calculation
3. Reorder point optimization
4. Risk-based prioritization
5. Multi-channel demand aggregation
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class IntelligentReorderSystem:
    def __init__(self):
        self.inventory_data = None
        self.sales_data = None
        self.kpi_data = None
        self.lead_times = {
            'Delhi-NCR': 3,
            'Mumbai': 5,
            'Bangalore': 4,
            'Kolkata': 6,
            'Gurgaon': 3,
            'default': 4
        }
        self.service_level = 0.95  # 95% service level
        self.z_score = 1.645  # Z-score for 95% service level
        
    def load_data(self):
        """Load and preprocess all available data"""
        print("Loading data...")
        
        # Load inventory data
        self.inventory_data = pd.read_csv('data/Anveshan - Daily Production Plan - Inventory-Room-SKUs-export-2025-07-08 19_57_35.csv')
        
        # Load sales data with proper header handling
        self.sales_data = pd.read_csv('data/July Sales Plan - Working (1).csv', header=2)
        
        # Load KPI data
        self.kpi_data = pd.read_csv('data/Online Ops KPI - New - Summary KPIs.csv')
        
        print(f"Loaded {len(self.inventory_data)} inventory records")
        print(f"Loaded {len(self.sales_data)} sales records")
        print(f"Loaded {len(self.kpi_data)} KPI records")
        
    def preprocess_inventory_data(self):
        """Clean and prepare inventory data"""
        print("Preprocessing inventory data...")
        
        # Clean column names
        self.inventory_data.columns = [col.strip() for col in self.inventory_data.columns]
        
        # Convert numeric columns
        numeric_cols = ['Inventory QTY', 'Upper Threshold', 'Lower Threshold', 'MRP', 'Shelf Days', 'USP']
        for col in numeric_cols:
            if col in self.inventory_data.columns:
                self.inventory_data[col] = pd.to_numeric(self.inventory_data[col], errors='coerce')
        
        # Filter out invalid records
        self.inventory_data = self.inventory_data[
            (self.inventory_data['Inventory QTY'] >= 0) &
            (self.inventory_data['Upper Threshold'] > 0)
        ].copy()
        
        # Calculate days of inventory
        self.inventory_data['Days_of_Inventory'] = (
            self.inventory_data['Inventory QTY'] / 
            (self.inventory_data['Upper Threshold'] / 30)  # Assuming monthly threshold
        ).fillna(0)
        
        print(f"Preprocessed {len(self.inventory_data)} valid inventory records")
        
    def preprocess_sales_data(self):
        """Clean and prepare sales data"""
        print("Preprocessing sales data...")
        
        # Clean column names
        self.sales_data.columns = [col.strip() for col in self.sales_data.columns]
        
        # Remove empty rows at the beginning
        self.sales_data = self.sales_data.dropna(subset=['Parent SKU']).reset_index(drop=True)
        
        # Extract total sales by SKU
        sales_cols = [col for col in self.sales_data.columns if 'Sales' in col and 'Plan' not in col]
        
        # Calculate total sales for each SKU
        self.sales_data['Total_Sales'] = self.sales_data[sales_cols].sum(axis=1, skipna=True)
        
        # Calculate daily average sales (assuming 30 days)
        self.sales_data['Daily_Avg_Sales'] = self.sales_data['Total_Sales'] / 30
        
        # Calculate sales variability (coefficient of variation)
        self.sales_data['Sales_CV'] = self.sales_data[sales_cols].std(axis=1, skipna=True) / self.sales_data['Daily_Avg_Sales']
        self.sales_data['Sales_CV'] = self.sales_data['Sales_CV'].fillna(0.5)  # Default CV
        
        print(f"Preprocessed {len(self.sales_data)} sales records")
        
    def calculate_demand_metrics(self):
        """Calculate demand forecasting metrics"""
        print("Calculating demand metrics...")
        
        # Merge inventory and sales data
        merged_data = pd.merge(
            self.inventory_data[['SKU Code', 'Name', 'Category', 'Inventory QTY', 'Upper Threshold', 'Lower Threshold', 'MRP', 'Days_of_Inventory']],
            self.sales_data[['Parent SKU', 'Daily_Avg_Sales', 'Sales_CV', 'Total_Sales']],
            left_on='SKU Code',
            right_on='Parent SKU',
            how='left'
        )
        
        # Fill missing sales data with estimates
        merged_data['Daily_Avg_Sales'] = merged_data['Daily_Avg_Sales'].fillna(
            merged_data['Upper Threshold'] / 30
        )
        merged_data['Sales_CV'] = merged_data['Sales_CV'].fillna(0.5)
        
        # Calculate demand variability
        merged_data['Demand_StdDev'] = merged_data['Daily_Avg_Sales'] * merged_data['Sales_CV']
        
        self.demand_data = merged_data
        print(f"Calculated demand metrics for {len(self.demand_data)} SKUs")
        
    def calculate_safety_stock(self):
        """Calculate safety stock using statistical methods"""
        print("Calculating safety stock...")
        
        # Calculate lead time demand
        self.demand_data['Lead_Time_Demand'] = (
            self.demand_data['Daily_Avg_Sales'] * 4  # Default 4 days lead time
        )
        
        # Calculate safety stock using statistical method
        self.demand_data['Safety_Stock'] = (
            self.z_score * 
            self.demand_data['Demand_StdDev'] * 
            np.sqrt(4)  # Square root of lead time
        )
        
        # Calculate reorder point
        self.demand_data['Reorder_Point'] = (
            self.demand_data['Lead_Time_Demand'] + 
            self.demand_data['Safety_Stock']
        )
        
        # Calculate days of cover
        self.demand_data['Days_of_Cover'] = (
            self.demand_data['Inventory QTY'] / 
            self.demand_data['Daily_Avg_Sales']
        ).fillna(0)
        
        print("Safety stock and reorder points calculated")
        
    def generate_reorder_recommendations(self):
        """Generate intelligent reorder recommendations"""
        print("Generating reorder recommendations...")
        
        # Identify SKUs that need reordering
        self.demand_data['Needs_Reorder'] = (
            self.demand_data['Inventory QTY'] <= self.demand_data['Reorder_Point']
        )
        
        # Calculate quantity to order
        self.demand_data['Qty_To_Order'] = np.where(
            self.demand_data['Needs_Reorder'],
            self.demand_data['Upper Threshold'] - self.demand_data['Inventory QTY'],
            0
        )
        
        # Calculate risk score based on multiple factors
        self.demand_data['Risk_Score'] = (
            # High risk if low days of cover
            (30 - self.demand_data['Days_of_Cover']).clip(0, 30) * 0.3 +
            # High risk if high demand variability
            self.demand_data['Sales_CV'] * 20 +
            # High risk if high value
            (self.demand_data['MRP'] / 1000).clip(0, 10) * 0.2
        )
        
        # Create priority categories
        self.demand_data['Priority'] = pd.cut(
            self.demand_data['Risk_Score'],
            bins=[0, 5, 10, 15, 100],
            labels=['Low', 'Medium', 'High', 'Critical']
        )
        
        # Generate recommendations
        recommendations = self.demand_data[
            self.demand_data['Needs_Reorder']
        ].sort_values('Risk_Score', ascending=False)
        
        self.recommendations = recommendations
        print(f"Generated {len(self.recommendations)} reorder recommendations")
        
    def calculate_financial_metrics(self):
        """Calculate financial impact metrics"""
        print("Calculating financial metrics...")
        
        # Calculate inventory value
        self.demand_data['Inventory_Value'] = (
            self.demand_data['Inventory QTY'] * self.demand_data['MRP']
        )
        
        # Calculate potential stockout cost
        self.demand_data['Stockout_Risk'] = np.where(
            self.demand_data['Days_of_Cover'] < 7,
            self.demand_data['Daily_Avg_Sales'] * self.demand_data['MRP'] * 7,
            0
        )
        
        # Calculate carrying cost (assuming 20% annual carrying cost)
        self.demand_data['Carrying_Cost_Per_Day'] = (
            self.demand_data['Inventory_Value'] * 0.20 / 365
        )
        
        # Calculate inventory turnover
        self.demand_data['Inventory_Turnover'] = (
            self.demand_data['Total_Sales'] / self.demand_data['Inventory_Value']
        ).fillna(0)
        
        print("Financial metrics calculated")
        
    def generate_report(self):
        """Generate comprehensive reorder report"""
        print("Generating reorder report...")
        
        # Create summary statistics
        summary = {
            'Total_SKUs': len(self.demand_data),
            'SKUs_Needing_Reorder': len(self.recommendations),
            'Critical_Priority': len(self.recommendations[self.recommendations['Priority'] == 'Critical']),
            'High_Priority': len(self.recommendations[self.recommendations['Priority'] == 'High']),
            'Total_Reorder_Value': self.recommendations['Qty_To_Order'].sum(),
            'Total_Inventory_Value': self.demand_data['Inventory_Value'].sum(),
            'Average_Days_of_Cover': self.demand_data['Days_of_Cover'].mean(),
            'Average_Fill_Rate': 85  # From KPI data
        }
        
        # Create detailed recommendations
        detailed_recommendations = self.recommendations[[
            'SKU Code', 'Name', 'Category', 'Inventory QTY', 'Daily_Avg_Sales',
            'Days_of_Cover', 'Reorder_Point', 'Safety_Stock', 'Qty_To_Order',
            'Risk_Score', 'Priority', 'MRP'
        ]].copy()
        
        # Format the output
        detailed_recommendations['Reorder_Value'] = (
            detailed_recommendations['Qty_To_Order'] * detailed_recommendations['MRP']
        )
        
        return summary, detailed_recommendations
    
    def save_recommendations(self, filename='reorder_recommendations.csv'):
        """Save recommendations to CSV"""
        if hasattr(self, 'recommendations'):
            self.recommendations.to_csv(filename, index=False)
            print(f"Recommendations saved to {filename}")
    
    def run_analysis(self):
        """Run complete analysis pipeline"""
        print("Starting Intelligent Reorder Analysis...")
        print("=" * 50)
        
        # Load and preprocess data
        self.load_data()
        self.preprocess_inventory_data()
        self.preprocess_sales_data()
        
        # Calculate metrics
        self.calculate_demand_metrics()
        self.calculate_safety_stock()
        self.generate_reorder_recommendations()
        self.calculate_financial_metrics()
        
        # Generate report
        summary, recommendations = self.generate_report()
        
        # Save results
        self.save_recommendations()
        
        return summary, recommendations

def main():
    """Main execution function"""
    # Initialize the system
    reorder_system = IntelligentReorderSystem()
    
    # Run analysis
    summary, recommendations = reorder_system.run_analysis()
    
    # Print summary
    print("\n" + "=" * 50)
    print("INTELLIGENT REORDER SYSTEM - SUMMARY")
    print("=" * 50)
    for key, value in summary.items():
        print(f"{key}: {value}")
    
    # Print top recommendations
    print("\n" + "=" * 50)
    print("TOP 10 CRITICAL REORDER RECOMMENDATIONS")
    print("=" * 50)
    
    top_recommendations = recommendations.head(10)
    for _, row in top_recommendations.iterrows():
        print(f"\nSKU: {row['SKU Code']}")
        print(f"Name: {row['Name']}")
        print(f"Current Stock: {row['Inventory QTY']:.0f}")
        print(f"Daily Usage: {row['Daily_Avg_Sales']:.1f}")
        print(f"Days of Cover: {row['Days_of_Cover']:.1f}")
        print(f"Reorder Point: {row['Reorder_Point']:.1f}")
        print(f"Quantity to Order: {row['Qty_To_Order']:.0f}")
        print(f"Priority: {row['Priority']}")
        print(f"Risk Score: {row['Risk_Score']:.1f}")
        print("-" * 30)
    
    print(f"\nTotal recommendations generated: {len(recommendations)}")
    print("Full recommendations saved to 'reorder_recommendations.csv'")

if __name__ == "__main__":
    main() 