#!/usr/bin/env python3
"""MAINFRAME MCP Server - Entry point for running as a module."""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.server import main

if __name__ == "__main__":
    main()