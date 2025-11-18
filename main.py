#!/usr/bin/env python3
"""
FITDATA Gym Management System
Main entry point for the application
"""

import sys
import os
import tkinter as tk

# Add current directory to Python path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

def main():
    """Main entry point"""
    try:
        from gui.main_window import FitDataApp
        
        root = tk.Tk()
        app = FitDataApp(root)
        root.mainloop()
        
    except ImportError as e:
        print(f"Import error: {e}")
        print("Make sure all required dependencies are installed:")
        print("pip install -r requirements.txt")
        return 1
    except Exception as e:
        print(f"Error starting application: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())