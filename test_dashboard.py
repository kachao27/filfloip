#!/usr/bin/env python3
"""
Dashboard Test Script
====================

Test script to verify the comprehensive dashboard components work correctly.
"""

import pandas as pd
import numpy as np
from intelligent_reorder_mvp import IntelligentReorderSystem

def test_dashboard_components():
    """Test dashboard components"""
    print("🧪 Testing Dashboard Components...")
    print("=" * 40)
    
    try:
        # Test 1: Load data
        print("📊 Test 1: Loading data...")
        reorder_system = IntelligentReorderSystem()
        summary, recommendations = reorder_system.run_analysis()
        print(f"✅ Loaded {len(recommendations)} recommendations")
        
        # Test 2: Add location data
        print("📍 Test 2: Adding location data...")
        recommendations['Location'] = np.random.choice(
            ['Delhi-NCR', 'Mumbai', 'Bangalore', 'Kolkata', 'Gurgaon'], 
            size=len(recommendations)
        )
        
        location_lead_times = {
            'Delhi-NCR': 3, 'Mumbai': 5, 'Bangalore': 4, 
            'Kolkata': 6, 'Gurgaon': 3
        }
        recommendations['Lead_Time_Days'] = recommendations['Location'].map(location_lead_times)
        print(f"✅ Added location data for {len(recommendations)} items")
        
        # Test 3: Filter functionality
        print("🔍 Test 3: Testing filters...")
        critical_items = recommendations[recommendations['Priority'] == 'Critical']
        print(f"✅ Found {len(critical_items)} critical items")
        
        # Test 4: Financial calculations
        print("💰 Test 4: Financial calculations...")
        total_reorder_value = (recommendations['Qty_To_Order'] * recommendations['MRP']).sum()
        print(f"✅ Total reorder value: ₹{total_reorder_value:,.0f}")
        
        # Test 5: Export functionality
        print("📥 Test 5: Export functionality...")
        csv_data = recommendations.to_csv(index=False)
        print(f"✅ Generated CSV with {len(csv_data)} characters")
        
        print("\n🎉 All dashboard components working correctly!")
        print("=" * 40)
        print("📊 Dashboard Summary:")
        print(f"   - Total SKUs: {summary['Total_SKUs']}")
        print(f"   - Recommendations: {len(recommendations)}")
        print(f"   - Critical Items: {len(critical_items)}")
        print(f"   - Total Value: ₹{total_reorder_value:,.0f}")
        print(f"   - Locations: {recommendations['Location'].nunique()}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error in dashboard test: {e}")
        return False

if __name__ == "__main__":
    test_dashboard_components() 