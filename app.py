#!/usr/bin/env python3
"""
Main application entry point for the Intelligent Reorder Dashboard
"""

import streamlit as st
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

# Import and run the main dashboard
if __name__ == "__main__":
    from comprehensive_dashboard import main
    main() 