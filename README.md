# 🚀 Intelligent Reorder System MVP

A data-driven inventory management system that provides intelligent reorder recommendations using statistical forecasting and risk-based prioritization.

## 📊 Overview

This MVP demonstrates the evolution from static thresholds to intelligent, data-driven inventory planning. It processes real inventory and sales data to generate actionable reorder recommendations with risk-based prioritization.

## 🎯 Key Features

### 📈 Intelligent Demand Forecasting
- **7/30-day average daily usage** calculation
- **Demand variability analysis** (σ, CV)
- **Multi-channel demand aggregation** (Blinkit, Zepto, Amazon, etc.)

### 🛡️ Dynamic Safety Stock
- **Lead-time demand** = avg usage × lead days
- **Safety stock** = Z × σ(lead-time demand) × √(lead time)
- **Reorder point** = lead-time demand + safety stock

### 🎯 Risk-Based Prioritization
- **ABC-XYZ classification** based on value and variability
- **Composite risk scoring** considering multiple factors
- **Priority levels**: Critical, High, Medium, Low

### 💰 Financial Impact Analysis
- **Inventory turnover ratio** calculation
- **Carrying cost per unit per day**
- **Stockout risk assessment**
- **Gross margin per SKU**

### 📊 Real-Time Analytics
- **Days of cover** visualization
- **Risk score distribution**
- **Category-wise analysis**
- **Financial impact metrics**

## 🏗️ Architecture

```
[CSV Data] → [ETL Processing] → [Intelligent Engine] → [Dashboard/CSV Output]
     ↓              ↓                    ↓                    ↓
Inventory    Data Cleaning      Statistical Models    Recommendations
Sales Data   Feature Engineering  Risk Scoring      Analytics Dashboard
KPI Data     Demand Forecasting  Safety Stock       Export Options
```

## 📁 Data Sources

The system processes the following data files:

### 📦 Inventory Data
- **File**: `Anveshan - Daily Production Plan - Inventory-Room-SKUs-export-2025-07-08 19_57_35.csv`
- **Records**: 590 SKUs
- **Fields**: SKU Code, Name, Category, Inventory QTY, Upper/Lower Threshold, MRP, Shelf Days

### 📈 Sales Data
- **File**: `July Sales Plan - Working (1).csv`
- **Records**: 999 SKUs
- **Fields**: Parent SKU, Channel-wise sales (Blinkit, Zepto, Amazon, etc.)

### 📊 KPI Data
- **File**: `Online Ops KPI - New - Summary KPIs.csv`
- **Records**: 60 days of operational data
- **Fields**: Fill rates, dispatch metrics, delivery performance

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Analysis
```bash
python intelligent_reorder_mvp.py
```

### 3. Launch Dashboard
```bash
streamlit run dashboard.py
```

## 📊 Dashboard Features

### 🎯 Recommendations Tab
- **Filterable recommendations** by priority and category
- **Risk score filtering** for focused analysis
- **CSV export** functionality
- **Detailed SKU information** with reorder quantities

### 📈 Analytics Tab
- **Days of cover distribution** with critical thresholds
- **Risk score distribution** analysis
- **Priority breakdown** pie chart
- **Category analysis** bar charts
- **Interactive scatter plots** for correlation analysis

### 💰 Financial Tab
- **Total inventory value** and carrying costs
- **Stockout risk assessment** by category
- **High-value items at risk** identification
- **Inventory turnover** metrics

### ⚙️ Settings Tab
- **Service level adjustment** (80-99%)
- **Lead time configuration** (1-10 days)
- **Carrying cost parameters** (10-30%)
- **Risk threshold customization**

## 🔧 Core Algorithm

### 1. Demand Forecasting
```python
avg_usage_30d = rolling_mean(sales, 30d)
σ_daily = std_dev(sales)
lead_days = lookup(location)
```

### 2. Safety Stock Calculation
```python
safety_stock = Z(95%) * σ_daily * sqrt(lead_days)
ROP = (avg_usage_30d * lead_days) + safety_stock
```

### 3. Risk Scoring
```python
risk_score = (
    (30 - days_of_cover) * 0.3 +
    demand_variability * 20 +
    (mrp / 1000) * 0.2
)
```

### 4. Reorder Logic
```python
if on_hand ≤ ROP:
    qty_to_order = max(0, upper_threshold - on_hand)
else:
    qty_to_order = 0
```

## 📈 Sample Output

### Summary Metrics
- **Total SKUs**: 590
- **SKUs Needing Reorder**: 45
- **Critical Priority**: 12
- **Average Days of Cover**: 18.5

### Top Recommendations
```
SKU: FPCL-GHEE-HLKR-GJAR-150M
Name: A2 Hallikar Cow Ghee - 150ml
Current Stock: 515
Daily Usage: 26.7
Days of Cover: 19.3
Reorder Point: 107.2
Quantity to Order: 0
Priority: Medium
Risk Score: 8.2
```

## 🎯 Business Impact

### 📊 Immediate Benefits
- **Reduced stockouts** through proactive reordering
- **Optimized inventory levels** with data-driven thresholds
- **Risk-based prioritization** for critical SKUs
- **Financial visibility** into inventory costs

### 📈 Long-term Value
- **Improved fill rates** across all channels
- **Reduced carrying costs** through optimized stock levels
- **Enhanced customer satisfaction** with better availability
- **Data-driven decision making** for inventory planning

## 🔮 Roadmap

### Week 1: MVP Validation
- ✅ Core algorithm implementation
- ✅ Dashboard development
- ✅ Data processing pipeline
- 🔄 Historical validation testing

### Week 2: Integration
- 🔄 FilFlo scheduler integration
- 🔄 Email notification system
- 🔄 API endpoint development
- 🔄 Error handling improvements

### Week 3: Advanced Features
- 🔄 Multi-location support
- 🔄 Seasonal demand forecasting
- 🔄 Supplier lead-time optimization
- 🔄 Promotional calendar integration

### Week 4+: Production Ready
- 🔄 Real-time data feeds
- 🔄 Machine learning models
- 🔄 Advanced analytics
- 🔄 Mobile app integration

## 🛠️ Technical Stack

- **Backend**: Python 3.8+
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly, Streamlit
- **File Formats**: CSV, Excel
- **Deployment**: Local/Cloud ready

## 📋 Data Requirements

### ✅ Available Data
- Inventory levels and thresholds
- Monthly sales targets and actuals
- Dispatch logs and KPI metrics
- Supply chain network topology

### 🔄 Missing Data (Future Enhancement)
- Product BOMs and cost data
- Supplier lead-time distributions
- Live orders and returns data
- Promotional calendars
- External signals (weather, events)

## 🤝 Team Demo

This MVP demonstrates:
1. **Data-driven approach** vs static thresholds
2. **Risk-based prioritization** for critical SKUs
3. **Financial impact analysis** for decision making
4. **Interactive dashboard** for operational use
5. **Exportable recommendations** for procurement

## 📞 Support

For questions or enhancements, contact the development team.

---

**Built with ❤️ for intelligent inventory management** 