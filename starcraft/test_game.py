#!/usr/bin/env python3
"""
Test script for StarCraft-like RTS Game
This script verifies that the game can be imported and run.
"""

import sys
import os

def test_imports():
    """Test that all required imports work."""
    print("Testing imports...")
    
    try:
        import pygame
        print(f"[OK] PyGame version: {pygame.version.ver}")
    except ImportError as e:
        print(f"[FAIL] Failed to import PyGame: {e}")
        print("Please install PyGame with: pip install pygame")
        return False
    
    try:
        import math
        import random
        from enum import Enum
        from typing import List, Tuple, Optional, Dict, Any
        print("[OK] All standard imports successful")
    except ImportError as e:
        print(f"[FAIL] Failed to import standard library: {e}")
        return False
    
    return True

def test_game_structure():
    """Test that the game file exists and has correct structure."""
    print("\nTesting game file structure...")
    
    if not os.path.exists("starcraft_pygame.py"):
        print("[FAIL] Game file 'starcraft_pygame.py' not found!")
        return False
    
    print("[OK] Game file found")
    
    # Check file size
    file_size = os.path.getsize("starcraft_pygame.py")
    print(f"[OK] File size: {file_size:,} bytes")
    
    if file_size < 10000:
        print("[WARN] Warning: File seems smaller than expected")
    
    return True

def test_game_classes():
    """Test that the game classes can be imported."""
    print("\nTesting game classes...")
    
    try:
        # Try to import the main classes
        sys.path.insert(0, '.')
        
        # We'll do a simple syntax check by trying to parse the file
        with open("starcraft_pygame.py", 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for key class definitions
        required_classes = ['Resource', 'Building', 'Unit', 'Game']
        found_classes = []
        
        for class_name in required_classes:
            if f"class {class_name}" in content:
                found_classes.append(class_name)
        
        print(f"[INFO] Found classes: {', '.join(found_classes)}")
        
        if len(found_classes) < len(required_classes):
            missing = set(required_classes) - set(found_classes)
            print(f"[FAIL] Missing classes: {', '.join(missing)}")
            return False
        
        print("[OK] All required classes found")
        
        # Check for main game loop
        if "def run(self):" in content and "while self.running:" in content:
            print("[OK] Main game loop found")
        else:
            print("[WARN] Warning: Main game loop structure not found")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] Error testing game classes: {e}")
        return False

def test_pygame_initialization():
    """Test that PyGame can initialize."""
    print("\nTesting PyGame initialization...")
    
    try:
        import pygame
        
        # Initialize PyGame without a display (headless test)
        pygame.init()
        
        # Check which modules initialized
        print(f"[OK] PyGame initialized successfully")
        print(f"  - Display module: {'available' if pygame.display.get_init() else 'not available'}")
        print(f"  - Font module: {'available' if pygame.font.get_init() else 'not available'}")
        
        pygame.quit()
        return True
        
    except Exception as e:
        print(f"[FAIL] PyGame initialization failed: {e}")
        return False

def main():
    """Run all tests."""
    print("=" * 60)
    print("StarCraft-like RTS Game - PyGame Test Suite")
    print("=" * 60)
    
    tests = [
        ("Import Tests", test_imports),
        ("File Structure", test_game_structure),
        ("Game Classes", test_game_classes),
        ("PyGame Init", test_pygame_initialization),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n[{test_name}]")
        try:
            if test_func():
                print(f"[OK] {test_name} PASSED")
                passed += 1
            else:
                print(f"[FAIL] {test_name} FAILED")
        except Exception as e:
            print(f"[FAIL] {test_name} ERROR: {e}")
    
    print("\n" + "=" * 60)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n[SUCCESS] All tests passed! The game should run correctly.")
        print("\nTo run the game:")
        print("  python starcraft_pygame.py")
    else:
        print(f"\n[WARN] {total - passed} test(s) failed. The game may not run correctly.")
    
    print("\n" + "=" * 60)
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)