#!/usr/bin/env python3
"""
Simple test for Gerrit CLI syntax
"""

import subprocess
import sys
import os

def test_syntax():
    """Test that the script can be imported without syntax errors"""
    try:
        import gerrit
        print("✓ gerrit module imports successfully")
        return True
    except SyntaxError as e:
        print(f"✗ Syntax error in gerrit.py: {e}")
        return False
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def test_help():
    """Test that help command works"""
    try:
        result = subprocess.run(
            [sys.executable, "gerrit.py", "--help"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0 and "usage:" in result.stdout.lower():
            print("✓ Help command works")
            return True
        else:
            print(f"✗ Help command failed: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("✗ Help command timed out")
        return False
    except Exception as e:
        print(f"✗ Unexpected error in help test: {e}")
        return False

def test_argparse():
    """Test argument parsing"""
    import argparse
    import gerrit

    # Mock sys.argv for testing
    test_args = [
        "gerrit.py",
        "projects",
        "--url", "https://example.com",
        "--user", "test",
        "--token", "test"
    ]

    original_argv = sys.argv
    try:
        sys.argv = test_args
        gerrit.main()
        print("✓ Argument parsing works (script executed)")
        return True
    except SystemExit as e:
        if e.code == 0:
            print("✓ Argument parsing works (exited cleanly)")
            return True
        else:
            print(f"✗ Argument parsing failed with exit code {e.code}")
            return False
    except Exception as e:
        print(f"✗ Argument parsing error: {e}")
        return False
    finally:
        sys.argv = original_argv

def main():
    print("Running Gerrit CLI tests...")
    print("-" * 40)

    tests = [
        ("Syntax check", test_syntax),
        ("Help command", test_help),
        ("Argument parsing", test_argparse),
    ]

    passed = 0
    total = len(tests)

    for name, test_func in tests:
        print(f"\nTest: {name}")
        print("-" * 20)
        if test_func():
            passed += 1

    print(f"\n{'='*40}")
    print(f"Tests passed: {passed}/{total}")

    if passed == total:
        print("All tests passed! ✓")
        return 0
    else:
        print("Some tests failed! ✗")
        return 1

if __name__ == "__main__":
    sys.exit(main())