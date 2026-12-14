#!/usr/bin/env python3
"""
Run the full JSON parser benchmark suite.

* generates the benchmark files (if necessary) with generate_benchmark_files.py
* builds the Fortran benchmark programs with fpm (release profile)
* runs every parser on every file (canada.json + data/*.json)
* writes results/results.json and results/results.md

Usage:
    python run_benchmarks.py [--min-time 1.0] [--min-reps 3] [--sizes small,medium,large]
                             [--libs json_fortran,tomlf,...] [--timeout 900]
"""

import argparse
import json
import os
import platform
import subprocess
import sys
import time

import generate_benchmark_files as gbf

# (name, kind, extra fpm flags) -- kind is 'fortran' or 'python'
LIBS = [
    ('read_file',      'fortran', None),
    ('json_fortran',   'fortran', None),
    ('json_fortran_c', 'fortran', None),
    ('json_fortran_str',   'fortran', None),
    ('json_fortran_c_str', 'fortran', None),
    ('jsonf',          'fortran', '-fno-tree-pta'),  # see README
    ('tomlf',          'fortran', None),
    ('rojff',          'fortran', None),
    ('jonquil',        'fortran', None),
    ('fson',           'fortran', None),
    ('fyajl',          'fortran', None),  # SAX parser: no tree is built
    ('fyajl_str',      'fortran', None),  # SAX parser: no tree is built
    ('json',           'python',  None),
    ('ujson',          'python',  None),
    ('rapidjson',      'python',  None),
]

LIB_LABELS = {
    'read_file':      'read file to a string (baseline)',
    'json_fortran':   '[json-fortran](https://github.com/jacobwilliams/json-fortran)',
    'json_fortran_c': '[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod)',
    'json_fortran_str':   '[json-fortran](https://github.com/jacobwilliams/json-fortran) (read file + parse string)',
    'json_fortran_c_str': '[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod, read file + parse string)',
    'jsonf':          '[jsonf](https://github.com/JeffIrwin/jsonf)',
    'tomlf':          '[toml-f](https://github.com/toml-f/toml-f)',
    'rojff':          '[rojff](https://gitlab.com/everythingfunctional/rojff)',
    'jonquil':        '[jonquil](https://github.com/toml-f/jonquil)',
    'fson':           '[fson](https://github.com/josephalevin/fson)',
    'fyajl':          '[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree)',
    'fyajl_str':      '[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree, read file + parse string)',
    'json':           'Python json',
    'ujson':          'Python ujson',
    'rapidjson':      'Python rapidjson',
}


def fpm_cmd(args, flag):
    cmd = ['fpm'] + args + ['--profile', 'release']
    if flag:
        cmd += ['--flag', flag]
    return cmd


def build_and_locate(libs):
    """Build the Fortran programs and return {lib: executable path}."""
    exes = {}
    flags = sorted({flag or '' for _, kind, flag in libs if kind == 'fortran'})
    for flag in flags:
        print(f'building (extra flags: "{flag}")...', flush=True)
        subprocess.run(fpm_cmd(['build'], flag), check=True, stdout=subprocess.DEVNULL)
    for name, kind, flag in libs:
        if kind != 'fortran':
            continue
        out = subprocess.run(fpm_cmd(['run', f'bench_{name}', '--runner', 'echo'], flag),
                             check=True, capture_output=True, text=True).stdout
        exes[name] = out.strip().splitlines()[-1].strip()
    return exes


def run_one(cmd, timeout):
    """Run a single benchmark command. Returns a result dict."""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {'status': 'timeout'}
    for line in p.stdout.splitlines():
        parts = line.split()
        if parts and parts[0] == 'RESULT' and p.returncode == 0:
            return {'status': 'ok', 'nreps': int(parts[2]),
                    'median': float(parts[3]), 'min': float(parts[4])}
    fail = [l for l in p.stdout.splitlines() if l.startswith('FAIL')]
    msg = fail[0] if fail else ((p.stdout + p.stderr).strip().splitlines() or [''])[0]
    return {'status': 'fail', 'returncode': p.returncode, 'message': msg[:200]}


def fmt_time(r):
    if r is None:
        return ''
    if r['status'] != 'ok':
        return r['status'].upper()
    t = r['median']
    if t < 1e-3:
        return f'{t*1e6:.1f} µs'
    if t < 1.0:
        return f'{t*1e3:.2f} ms'
    return f'{t:.2f} s'


def fmt_size(n):
    if n < 1e6:
        return f'{n/1e3:.0f} KB'
    return f'{n/1e6:.1f} MB'


def markdown(results, files, libs):
    """Markdown tables: one per size class, plus a throughput table for the large files."""
    lines = []
    groups = [('small', [f for f in files if f['size_class'] == 'small']),
              ('medium', [f for f in files if f['size_class'] == 'medium']),
              ('large', [f for f in files if f['size_class'] == 'large'])]
    for size_class, group in groups:
        if not group:
            continue
        lines.append(f'#### {size_class.capitalize()} files\n')
        lines.append('Library | ' + ' | '.join(
            f"{f['label']} ({fmt_size(f['bytes'])})" for f in group))
        lines.append('--- | ' + ' | '.join('---:' for _ in group))
        for lib in libs:
            row = [fmt_time(results.get(f['name'], {}).get(lib)) for f in group]
            lines.append(f'{LIB_LABELS[lib]} | ' + ' | '.join(row))
        lines.append('')

    large = [f for f in files if f['size_class'] == 'large']
    if large:
        lines.append('#### Throughput on the large files (MB/s, higher is better)\n')
        lines.append('Library | ' + ' | '.join(f['label'] for f in large))
        lines.append('--- | ' + ' | '.join('---:' for _ in large))
        for lib in libs:
            if lib == 'read_file':
                continue
            row = []
            for f in large:
                r = results.get(f['name'], {}).get(lib)
                if r is None:
                    row.append('')
                elif r['status'] != 'ok':
                    row.append(r['status'].upper())
                else:
                    row.append(f"{f['bytes'] / r['median'] / 1e6:.1f}")
            lines.append(f'{LIB_LABELS[lib]} | ' + ' | '.join(row))
        lines.append('')
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--min-time', type=float, default=1.0,
                        help='minimum total time to spend on each parser/file [sec]')
    parser.add_argument('--min-reps', type=int, default=3, help='minimum repetitions')
    parser.add_argument('--max-reps', type=int, default=10000, help='maximum repetitions')
    parser.add_argument('--sizes', default='small,medium,large', help='size classes to run')
    parser.add_argument('--categories', default=','.join(gbf.CATEGORIES), help='file categories to run')
    parser.add_argument('--libs', default=','.join(l[0] for l in LIBS), help='libraries to run')
    parser.add_argument('--timeout', type=float, default=900, help='timeout per run [sec]')
    parser.add_argument('--outdir', default='results', help='output directory')
    args = parser.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    os.chdir(here)

    sizes = args.sizes.split(',')
    categories = args.categories.split(',')
    selected = args.libs.split(',')
    libs = [l for l in LIBS if l[0] in selected]

    # generate the data files if necessary
    subprocess.run([sys.executable, 'generate_benchmark_files.py'], check=True)

    files = []
    if 'medium' in sizes:
        files.append({'name': 'canada', 'path': 'canada.json', 'label': 'canada',
                      'size_class': 'medium'})
    for size in sizes:
        for cat in categories:
            files.append({'name': f'{cat}_{size}', 'path': os.path.join('data', f'{cat}_{size}.json'),
                          'label': cat, 'size_class': size})
    for f in files:
        f['bytes'] = os.path.getsize(f['path'])

    exes = build_and_locate(libs)

    results = {}
    t_start = time.time()
    for f in files:
        print(f"\n{f['path']} ({fmt_size(f['bytes'])})", flush=True)
        results[f['name']] = {}
        for name, kind, _ in libs:
            opts = [str(args.min_time), str(args.min_reps), str(args.max_reps)]
            if kind == 'fortran':
                cmd = [exes[name], f['path']] + opts
            else:
                cmd = [sys.executable, 'bench_python.py', name, f['path']] + opts
            r = run_one(cmd, args.timeout)
            results[f['name']][name] = r
            extra = f" ({r['nreps']} reps)" if r['status'] == 'ok' else f" {r.get('message', '')}"
            print(f'  {name:16s} {fmt_time(r):>12s}{extra}', flush=True)
    print(f'\ntotal time: {time.time() - t_start:.0f} s')

    lib_names = [l[0] for l in libs]
    os.makedirs(args.outdir, exist_ok=True)
    with open(os.path.join(args.outdir, 'results.json'), 'w') as fh:
        json.dump({'platform': platform.platform(), 'machine': platform.machine(),
                   'files': files, 'results': results}, fh, indent=2)
    md = markdown(results, files, lib_names)
    with open(os.path.join(args.outdir, 'results.md'), 'w') as fh:
        fh.write(md + '\n')
    print('\n' + md)


if __name__ == '__main__':
    main()
