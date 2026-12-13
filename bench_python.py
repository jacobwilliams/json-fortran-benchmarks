"""
Python counterpart of the Fortran `bench_*` programs (see src/bench_utils.f90).

Usage:
    python bench_python.py <lib> <file> [min_time] [min_reps] [max_reps]

where <lib> is one of: json, ujson, rapidjson

Writes a single line: RESULT <lib> <nreps> <median_sec> <min_sec>
"""

import importlib
import statistics
import sys
import time


def main():
    lib = sys.argv[1]
    path = sys.argv[2]
    min_time = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    min_reps = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    max_reps = int(sys.argv[5]) if len(sys.argv) > 5 else 10000

    mod = importlib.import_module(lib)

    times = []
    total = 0.0
    while len(times) < max_reps and (len(times) < min_reps or total < min_time):
        tic = time.perf_counter()
        with open(path, 'r', encoding='utf-8') as f:
            d = mod.load(f)
        dt = time.perf_counter() - tic
        del d
        times.append(dt)
        total += dt

    print(f'RESULT {lib} {len(times)} {statistics.median(times):.6e} {min(times):.6e}')


if __name__ == '__main__':
    main()
