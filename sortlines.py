#!/usr/bin/env python3
"""Sort lines with multiple strategies."""
import sys, argparse, re
def natural_key(s):
    return [int(c) if c.isdigit() else c.lower() for c in re.split(r'(\d+)', s)]
def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", nargs="?"); p.add_argument("-r", "--reverse", action="store_true")
    p.add_argument("-u", "--unique", action="store_true"); p.add_argument("-n", "--numeric", action="store_true")
    p.add_argument("--natural", action="store_true"); p.add_argument("--random", action="store_true")
    p.add_argument("-k", "--key", type=int, help="Sort by field number (1-based)")
    p.add_argument("-d", "--delimiter", default=None)
    a = p.parse_args()
    lines = (open(a.file) if a.file else sys.stdin).read().splitlines()
    if a.unique: lines = list(dict.fromkeys(lines))
    if a.random: import random; random.shuffle(lines)
    elif a.natural: lines.sort(key=natural_key, reverse=a.reverse)
    elif a.numeric: lines.sort(key=lambda x: float(re.search(r'-?\d+\.?\d*', x).group()) if re.search(r'-?\d+\.?\d*', x) else 0, reverse=a.reverse)
    elif a.key: lines.sort(key=lambda x: x.split(a.delimiter)[a.key-1] if len(x.split(a.delimiter)) >= a.key else "", reverse=a.reverse)
    else: lines.sort(reverse=a.reverse)
    print("\n".join(lines))
if __name__ == "__main__": main()
