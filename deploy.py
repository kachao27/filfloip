#!/usr/bin/env python3
"""
Quick deployment and testing script
"""

import subprocess
import sys
import os
import webbrowser
import time

def check_requirements():
    """Check if all required packages are installed"""
    try:
        import streamlit
        import pandas
        import plotly
        import numpy
        print("✅ All required packages installed")
        return True
    except ImportError as e:
        print(f"❌ Missing package: {e}")
        print("Installing requirements...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        return True

def test_dashboard():
    """Test if dashboard loads without errors"""
    print("🧪 Testing dashboard...")
    try:
        # Import the main function to check for syntax errors
        from comprehensive_dashboard import main
        print("✅ Dashboard code is valid")
        return True
    except Exception as e:
        print(f"❌ Dashboard error: {e}")
        return False

def launch_local():
    """Launch dashboard locally"""
    print("🚀 Launching dashboard locally...")
    print("📍 Dashboard will be available at: http://localhost:8501")
    time.sleep(2)
    webbrowser.open("http://localhost:8501")
    
    # Launch streamlit
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", 
        "comprehensive_dashboard.py",
        "--server.port=8501",
        "--server.address=localhost"
    ])

def launch_network():
    """Launch dashboard for network access"""
    print("🌐 Launching dashboard for network access...")
    print("📍 Dashboard will be available at: http://YOUR_IP:8501")
    
    # Launch streamlit with network access
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", 
        "comprehensive_dashboard.py",
        "--server.port=8501",
        "--server.address=0.0.0.0"
    ])

def main():
    print("🚀 FilFlo Intelligent Reorder Dashboard Deployment")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        return
    
    # Test dashboard
    if not test_dashboard():
        return
    
    print("\nDeployment Options:")
    print("1. 💻 Local only (localhost:8501)")
    print("2. 🌐 Network access (share with team)")
    print("3. ☁️  Show cloud deployment instructions")
    
    choice = input("\nSelect option (1-3): ").strip()
    
    if choice == "1":
        launch_local()
    elif choice == "2":
        launch_network()
    elif choice == "3":
        print("\n☁️  CLOUD DEPLOYMENT OPTIONS:")
        print("\n🎯 FASTEST: Streamlit Community Cloud")
        print("1. Go to: https://share.streamlit.io")
        print("2. Connect GitHub")
        print("3. Select this repo")
        print("4. Set main file: comprehensive_dashboard.py")
        print("5. Deploy!")
        print("\n🔗 More options in DEPLOYMENT.md")
    else:
        print("Invalid option")

if __name__ == "__main__":
    main() 