#!/usr/bin/env python3
"""Run the test bot analysis directly."""

import subprocess
import sys

print("🚀 Running Code Review Partner Demo")
print("=" * 60)

# Check if the test file exists
try:
    with open("test_bot_analysis.py", "r") as f:
        print("✅ Found test_bot_analysis.py")
except FileNotFoundError:
    print("❌ test_bot_analysis.py not found")
    sys.exit(1)

print("\n🔍 Executing analysis...")
print("-" * 60)

try:
    # Run the test bot analysis
    result = subprocess.run(
        [sys.executable, "test_bot_analysis.py"],
        capture_output=True,
        text=True,
        timeout=30
    )
    
    print(result.stdout)
    
    if result.stderr:
        print("\n⚠️  Warnings/Errors:")
        print(result.stderr[:500])  # Limit error output
    
except subprocess.TimeoutExpired:
    print("❌ Script timed out after 30 seconds")
except Exception as e:
    print(f"❌ Error running demo: {e}")

print("=" * 60)
print("✅ Demo complete!")
print("\n📋 The bot would analyze test_example.py and identify:")
print("• Code quality issues (formatting, complexity)")
print("• Pattern violations (bare excepts, missing docstrings)")
print("• Architecture concerns (too many parameters)")
print("• Security considerations")
print("• Good practices to highlight")