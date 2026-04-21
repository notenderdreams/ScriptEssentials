#!/usr/bin/env python3

"""
Usage:
    ./filegen.py '<pattern>'

Always wrap the pattern in quotes ('') to prevent shell expansion.

Pattern format:
    <prefix>$(start,end)<suffix>

Examples:
    ./filegen.py 'file$(1,3).cpp'
        → file1.cpp, file2.cpp, file3.cpp

    ./filegen.py 'file$(01,10).cpp'
        → file01.cpp ... file10.cpp  (zero-padded)

    ./filegen.py '230041234_L02_T0$(1,3).cpp'
        → 230041234_L02_T01.cpp
          230041234_L02_T02.cpp
          230041234_L02_T03.cpp

Behavior:
    - If no $(start,end) pattern is found → creates a single file
    - Overwrites files if they already exist
"""

import sys
import re

TEMP = """#include <bits/stdc++.h>
using namespace std;

int main() {
    
}
"""

def write_file(filename):
    with open(filename, "w") as f:
        f.write(TEMP)

def print_log(filename):
    print(f"{filename} created.")

def expand_pattern(pattern):
    # Supports: file$(01,10).cpp
    m = re.match(r'(.+?)\$\((\d+),(\d+)\)(.*)', pattern)

    if not m:
        write_file(pattern)
        print_log(pattern)
        return

    prefix, start_str, end_str, suffix = m.groups()

    start, end = int(start_str), int(end_str)

    # Detect padding width from input (e.g., "01" → width=2)
    width = max(len(start_str), len(end_str))

    for i in range(start, end + 1):
        num = str(i).zfill(width)
        filename = f"{prefix}{num}{suffix}"
        write_file(filename)
        print_log(filename)

def main():
    if len(sys.argv) < 2:
        print("Usage: script.py <pattern>")
        sys.exit(1)

    pattern = sys.argv[1]
    expand_pattern(pattern)

if __name__ == "__main__":
    main()
