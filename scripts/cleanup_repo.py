#!/usr/bin/env python3
"""
Repository Cleanup Script
Checks and reports on repository structure and temporary files.
"""

import os
import sys
from pathlib import Path

def print_directory_structure(startpath='.', max_depth=3, current_depth=0):
    """Print directory structure in a tree format."""
    if current_depth > max_depth:
        return
    
    for item in sorted(os.listdir(startpath)):
        if item.startswith('.') and item != '.git':
            continue
            
        path = os.path.join(startpath, item)
        indent = '  ' * current_depth
        
        if os.path.isdir(path):
            print(f'{indent}{item}/')
            if current_depth < max_depth:
                print_directory_structure(path, max_depth, current_depth + 1)
        else:
            print(f'{indent}{item}')

def check_temporary_files():
    """Check for temporary files (Excel lock files, etc.)."""
    print("[INFO] Checking for temporary files...")
    temp_files = []
    
    for root, dirs, files in os.walk('.'):
        # Skip hidden directories
        dirs[:] = [d for d in dirs if not d.startswith('.')]
        
        for file in files:
            # Check for Excel temporary files
            if file.startswith('~$'):
                temp_files.append(os.path.join(root, file))
            # Check for other common temporary patterns
            elif file.endswith('.tmp') or file.endswith('.temp'):
                temp_files.append(os.path.join(root, file))
    
    if temp_files:
        print("[WARNING] Found temporary files:")
        for temp_file in temp_files:
            print(f"  {temp_file}")
        print("\n[INFO] These files are usually safe to delete if the corresponding")
        print("       application (Excel, etc.) is closed.")
    else:
        print("[OK] No temporary files found.")
    
    return temp_files

def check_directory_structure():
    """Verify the organized directory structure."""
    print("\n[INFO] Checking directory structure...")
    
    expected_dirs = [
        'starcraft',
        'reinforcement_learning', 
        'sse_data',
        'ai_reports',
        'scripts',
        'docs'
    ]
    
    missing_dirs = []
    for dir_name in expected_dirs:
        if not os.path.exists(dir_name):
            missing_dirs.append(dir_name)
    
    if missing_dirs:
        print("[WARNING] Missing expected directories:")
        for dir_name in missing_dirs:
            print(f"  {dir_name}/")
    else:
        print("[OK] All expected directories exist.")
    
    return missing_dirs

def main():
    """Main cleanup function."""
    print("=" * 60)
    print("Repository Cleanup and Structure Check")
    print("=" * 60)
    
    # Check current directory
    print(f"\n[INFO] Current directory: {os.path.abspath('.')}")
    
    # Check for temporary files
    temp_files = check_temporary_files()
    
    # Check directory structure
    missing_dirs = check_directory_structure()
    
    # Print directory structure
    print("\n[INFO] Current repository structure:")
    print_directory_structure('.', max_depth=2)
    
    # Summary
    print("\n" + "=" * 60)
    print("Cleanup Summary:")
    print("=" * 60)
    
    if temp_files:
        print(f"[ACTION] Found {len(temp_files)} temporary file(s) to clean up")
        print("         Close Excel/Word and delete ~$ files if safe")
    
    if missing_dirs:
        print(f"[ACTION] {len(missing_dirs)} expected directory(ies) missing")
        print("         Consider creating: " + ", ".join(missing_dirs))
    
    if not temp_files and not missing_dirs:
        print("[SUCCESS] Repository structure looks good!")
    
    print("\n[INFO] Cleanup check complete.")

if __name__ == "__main__":
    main()