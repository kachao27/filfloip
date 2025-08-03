#!/bin/bash

echo "🚀 Launching Working Intelligent Reorder Dashboard..."
echo "=============================================="
echo "📊 Loading dashboard with:"
echo "   - Clean, modern UI"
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
echo "📱 Open your browser and go to: http://localhost:8508"
echo "⏹️  Press Ctrl+C to stop the dashboard"
echo ""

python3 -m streamlit run comprehensive_dashboard.py --server.port 8508 