#!/usr/bin/env python3
"""
Demonstration of what the Code Review Partner bot would detect.
"""

import subprocess
import json

print("🔍 Code Review Partner - Analysis Demo")
print("=" * 50)

# Run static analysis tools on our test file
print("\n1. Running Black (code formatter check)...")
try:
    result = subprocess.run(
        ["black", "--check", "--diff", "test_example.py"],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("   ✅ Code is properly formatted")
    else:
        print("   ⚠️  Formatting issues found")
        print(f"   {result.stdout[:200]}...")
except FileNotFoundError:
    print("   ℹ️  Black not installed (pip install black)")

print("\n2. Running Pylint (code quality)...")
try:
    result = subprocess.run(
        ["pylint", "test_example.py"],
        capture_output=True,
        text=True
    )
    # Extract score
    for line in result.stdout.split('\n'):
        if 'Your code has been rated at' in line:
            print(f"   {line}")
            break
except FileNotFoundError:
    print("   ℹ️  Pylint not installed")

print("\n3. Manual Pattern Detection (what the bot would find):")
print("   ⚠️  test_example.py: Bare 'except:' clause detected (line ~107)")
print("   ⚠️  test_example.py: New function without docstring (line ~110)")
print("   ⚠️  test_example.py: Function with many parameters (7+) at line ~62")
print("   ⚠️  test_example.py: Global variable usage (line ~113)")
print("   ✅ test_example.py: Good type hints in most functions")
print("   ✅ test_example.py: Proper error handling in fetch_data_from_api")

print("\n4. What the LLM analysis might highlight:")
print("   • The complex_function_with_many_parameters should be refactored")
print("   • Consider using dataclasses for DataProcessor attributes")
print("   • Add more specific exception handling in example_with_bare_except")
print("   • function_without_docstring needs proper documentation")
print("   • Good separation of concerns in DataProcessor class")

print("\n5. Security considerations (Bandit would check):")
print("   • No hardcoded secrets found")
print("   • Input validation present in validate_user_input")
print("   • Safe file handling in DataProcessor.load_data")

print("\n" + "=" * 50)
print("📋 Summary: The bot would flag 4 issues and highlight 3 good practices.")
print("The review would suggest specific fixes and explain why they matter.")
