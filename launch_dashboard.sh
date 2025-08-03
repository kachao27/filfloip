#!/bin/bash

echo "🚀 Launching Intelligent Reorder Dashboard..."
echo "=============================================="
echo "📊 Loading comprehensive dashboard with:"
echo "   - SKU-wise recommendations"
echo "   - Location-wise analysis"
echo "   - Financial impact metrics"
echo "   - Download functionality"
echo "=============================================="

# Check if dependencies are installed
if ! python3 -c "import streamlit, plotly, pandas" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip3 install -r requirements.txt
fi

# Launch the dashboard
echo "🌐 Starting dashboard..."
echo "📱 Open your browser and go to: http://localhost:8501"
echo "⏹️  Press Ctrl+C to stop the dashboard"
echo ""

streamlit run comprehensive_dashboard.py --server.port 8501 