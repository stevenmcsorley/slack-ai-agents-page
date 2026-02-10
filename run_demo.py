#!/usr/bin/env python3
"""Run the test bot analysis demonstration."""

import subprocess
import sys

print("Running Code Review Partner demo...")
print("=" * 50)

# Run the test_bot_analysis.py script
try:
    result = subprocess.run(
        [sys.executable, "test_bot_analysis.py"],
        capture_output=True,
        text=True
    )
    
    print(result.stdout)
    
    if result.stderr:
        print("Errors:")
        print(result.stderr)
        
except Exception as e:
    print(f"Error running demo: {e}")

print("=" * 50)
print("Demo complete!")