#!/usr/bin/env python3
"""
Task Tackler - Streamlit App Runner
Simple script to run the Streamlit app with proper configuration
"""

import subprocess
import sys
import os

def main():
    """Run the Streamlit app"""
    try:
        # Check if streamlit is installed
        import streamlit
        print("Starting Task Tackler...")
        print("The app will open in your default browser at http://localhost:8501")
        print("Press Ctrl+C to stop the app")
        
        # Run streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false"
        ])
        
    except ImportError:
        print("Error: Streamlit is not installed.")
        print("Please install it using: pip install -r requirements.txt")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nApp stopped by user.")
    except Exception as e:
        print(f"Error running the app: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
