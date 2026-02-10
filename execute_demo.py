#!/usr/bin/env python3
"""Execute the test bot analysis directly."""

import subprocess
import sys

print("🚀 Executing Code Review Partner Demo")
print("=" * 60)

# First, let's check what files we have
print("📁 Files in workspace:")
try:
    result = subprocess.run(["ls", "-la"], capture_output=True, text=True)
    print(result.stdout)
except Exception as e:
    print(f"Error listing files: {e}")

print("\n🔍 Running test_bot_analysis.py...")
print("-" * 60)

try:
    # Execute the test bot analysis
    result = subprocess.run(
        [sys.executable, "test_bot_analysis.py"],
        capture_output=True,
        text=True
    )
    
    print(result.stdout)
    
    if result.stderr:
        print("\n⚠️  Warnings/Errors:")
        print(result.stderr)
    
except FileNotFoundError:
    print("Error: test_bot_analysis.py not found")
except Exception as e:
    print(f"Error running demo: {e}")

print("=" * 60)
print("✅ Demo execution complete!")
print("\n📋 Summary: The Code Review Partner bot would analyze the test_example.py file")
print("and identify code quality issues, pattern violations, and good practices.")
print("\nNext steps:")
print("1. Push files to GitHub repository")
print("2. Set up OPENAI_API_KEY secret")
print("3. Create a test pull request to trigger the bot")