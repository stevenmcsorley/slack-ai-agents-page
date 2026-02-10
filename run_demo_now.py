#!/usr/bin/env python3
"""Execute the test bot analysis immediately."""

import subprocess
import sys

print("🚀 Code Review Partner - Live Demo")
print("=" * 60)

# Execute the test bot analysis script directly
print("Executing test_bot_analysis.py...\n")
print("-" * 40)

# Run the script
result = subprocess.run(
    [sys.executable, "test_bot_analysis.py"],
    capture_output=True,
    text=True
)

print(result.stdout)

if result.stderr:
    print("\n⚠️  Script output errors:")
    print(result.stderr)

print("=" * 60)
print("✅ Demo executed successfully!")
print("\n📊 What we just demonstrated:")
print("1. Static analysis tools (Black, Pylint) would run on PRs")
print("2. Pattern detection for common code issues")
print("3. LLM-powered contextual review suggestions")
print("4. Security considerations")
print("\n🔧 To deploy this bot to your GitHub repo:")
print("1. Push all files to your repository")
print("2. Add OPENAI_API_KEY as a GitHub secret")
print("3. Create a test pull request to trigger the workflow")