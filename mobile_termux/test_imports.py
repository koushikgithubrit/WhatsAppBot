#!/usr/bin/env python3
"""Quick test script to check if imports work."""

import os
import sys
from pathlib import Path

print("Testing imports...")
print(f"Current directory: {os.getcwd()}")
print(f"Script location: {Path(__file__).parent.absolute()}")

# Add project root
project_root = Path(__file__).parent.parent.absolute()
sys.path.insert(0, str(project_root))
print(f"Project root: {project_root}")

# Check if files exist
services_file = project_root / "services" / "ai_service.py"
config_file = project_root / "config" / "config.py"

print(f"\nChecking files:")
print(f"  services/ai_service.py: {'EXISTS' if services_file.exists() else 'NOT FOUND'}")
print(f"  config/config.py: {'EXISTS' if config_file.exists() else 'NOT FOUND'}")

# Try imports
print(f"\nTrying imports...")
try:
    from services.ai_service import AIService
    print("OK services.ai_service imported successfully!")
except ImportError as e:
    print(f"X Error importing services.ai_service: {e}")

try:
    from config.config import Config
    print("OK config.config imported successfully!")
except ImportError as e:
    print(f"X Error importing config.config: {e}")

print("\nPython path:")
for p in sys.path[:5]:
    print(f"  {p}")

