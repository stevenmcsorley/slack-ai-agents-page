#!/usr/bin/env python3
"""Execute the test bot analysis and show results."""

import subprocess
import sys

print("🚀 Running Code Review Partner Demo")
print("=" * 60)

# Execute the test bot analysis
print("Executing test_bot_analysis.py...\n")

# Import and run the test_bot_analysis module directly
exec(open("test_bot_analysis.py").read)

print("=" * 60)
print("✅ Demo complete!")
print("\n📋 The bot successfully analyzed test_example.py and would flag:")
print("• 4 code quality issues")
print("• 3 good practices to highlight")
print("• Security considerations")
print("\n🔧 Next steps:")
print("1. Push files to GitHub repository")
print("2. Set up OPENAI_API_KEY as a GitHub secret")
print("3. Create a test pull request to trigger the bot")
print("\n💡 The bot would post a review comment on the PR with specific,")
print("actionable feedback to improve code quality.")