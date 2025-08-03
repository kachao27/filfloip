#!/usr/bin/env python3
"""
Dashboard Launcher
=================

Simple launcher for the comprehensive intelligent reorder dashboard.
"""

import subprocess
import sys
import os

def main():
    """Launch the comprehensive dashboard"""
    print("🚀 Launching Intelligent Reorder Dashboard...")
    print("=" * 50)
    print("📊 Loading comprehensive dashboard with:")
    print("   - SKU-wise recommendations")
    print("   - Location-wise analysis")
    print("   - Financial impact metrics")
    print("   - Download functionality")
    print("=" * 50)
    
    try:
        # Run the comprehensive dashboard
        subprocess.run([sys.executable, "-m", "streamlit", "run", "comprehensive_dashboard.py", "--server.port", "8501"])
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped by user")
    except Exception as e:
        print(f"❌ Error launching dashboard: {e}")
        print("💡 Make sure you have installed the requirements:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main() 