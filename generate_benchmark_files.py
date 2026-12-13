#!/usr/bin/env python3
"""
Generate the JSON benchmark suite: small, medium and large files with
different kinds of structure/complexity. Output is deterministic (fixed seeds).

Categories (in roughly increasing structural complexity):

* ``numeric`` -- arrays of [x, y, z] coordinate triples with full precision
  floats (similar to ``canada.json``). Flat structure, stresses number parsing.
* ``strings`` -- objects with long text strings containing escape sequences
  (``\\n``, ``\\t``, ``\\r``, ``\\"``, ``\\\\``) and non-ASCII (raw UTF-8)
  characters. Stresses string handling. (Non-ASCII characters are written as
  UTF-8 rather than ``\\uXXXX`` escapes since the toml-f and jonquil JSON
  lexers do not support ``\\u`` escapes.)
* ``records`` -- typical "API response" records: mixed types, small nested
  objects/arrays, ~3 levels deep, pretty printed.
* ``nested`` -- randomly generated, deeply nested (up to 8 levels) mixed
  objects/arrays with random keys (via ``generate_json.JSONGenerator``),
  pretty printed.

Sizes: small (~10 KB), medium (~1 MB), large (~20 MB).

Files are written to ``data/<category>_<size>.json``.

Usage:
    python generate_benchmark_files.py [--outdir data] [--force]
"""

import argparse
import json
import os
import random

from generate_json import JSONGenerator

SIZES = {
    'small': 10_000,
    'medium': 1_000_000,
    'large': 20_000_000,
}

CATEGORIES = ['numeric', 'strings', 'records', 'nested']

# compact output for flat/number/string heavy files, pretty printed for the
# more structured ones (common for config files and API dumps).
INDENT = {
    'numeric': None,
    'strings': None,
    'records': 2,
    'nested': 2,
}

WORDS = ('alpha bravo charlie delta echo foxtrot golf hotel india juliet kilo lima '
         'mike november oscar papa quebec romeo sierra tango uniform victor whiskey '
         'xray yankee zulu fortran json parser benchmark array object string number').split()

UNICODE_CHARS = 'éèüöäßñçøåΩπΣλμ∑∞≈→✓★你好世界日本語한국어😀🚀🌍'


def make_numeric_item(rng: random.Random):
    """A 'feature' with a polygon of full-precision coordinate triples."""
    npts = rng.randint(10, 200)
    x0, y0 = rng.uniform(-180, 180), rng.uniform(-90, 90)
    coords = [[x0 + rng.uniform(-1, 1), y0 + rng.uniform(-1, 1), rng.uniform(0, 5000)]
              for _ in range(npts)]
    return {'id': rng.randint(0, 10**9), 'coordinates': coords}


def make_text(rng: random.Random, nwords: int) -> str:
    parts = []
    for _ in range(nwords):
        r = rng.random()
        if r < 0.05:
            parts.append(rng.choice(UNICODE_CHARS) * rng.randint(1, 3))
        elif r < 0.08:
            parts.append(rng.choice(['\n', '\t', '"quoted"', 'back\\slash', 'a/b', '\r\n']))
        else:
            parts.append(rng.choice(WORDS))
    return ' '.join(parts)


def make_strings_item(rng: random.Random):
    return {
        'title': make_text(rng, rng.randint(3, 10)),
        'body': make_text(rng, rng.randint(20, 200)),
        'comments': [make_text(rng, rng.randint(5, 30)) for _ in range(rng.randint(0, 5))],
    }


def make_records_item(rng: random.Random, i: int):
    first = rng.choice(WORDS).capitalize()
    last = rng.choice(WORDS).capitalize()
    return {
        'id': i,
        'guid': ''.join(rng.choice('0123456789abcdef') for _ in range(32)),
        'isActive': rng.random() < 0.5,
        'balance': round(rng.uniform(0, 100000), 2),
        'age': rng.randint(18, 99),
        'name': f'{first} {last}',
        'email': f'{first.lower()}.{last.lower()}@example.com',
        'registered': f'20{rng.randint(10, 26):02d}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}T12:00:00Z',
        'latitude': rng.uniform(-90, 90),
        'longitude': rng.uniform(-180, 180),
        'tags': [rng.choice(WORDS) for _ in range(rng.randint(0, 7))],
        'address': {
            'street': f'{rng.randint(1, 9999)} {rng.choice(WORDS).capitalize()} St',
            'city': rng.choice(WORDS).capitalize(),
            'zip': f'{rng.randint(0, 99999):05d}',
        },
        'friends': [{'id': rng.randint(0, 10**6), 'name': rng.choice(WORDS)}
                    for _ in range(rng.randint(0, 4))],
        'manager': None if rng.random() < 0.7 else rng.randint(0, 10**6),
    }


def make_nested_item(gen: JSONGenerator):
    return gen.generate()


def generate(category: str, target: int, seed: int):
    """Generate a document whose serialized size is approximately ``target`` bytes."""
    rng = random.Random(seed)
    gen = JSONGenerator(max_depth=8, max_breadth=6, random_seed=seed)
    indent = INDENT[category]

    items = []
    size = 0
    i = 0
    while size < target:
        if category == 'numeric':
            item = make_numeric_item(rng)
        elif category == 'strings':
            item = make_strings_item(rng)
        elif category == 'records':
            item = make_records_item(rng, i)
        elif category == 'nested':
            item = make_nested_item(gen)
        else:
            raise ValueError(category)
        items.append(item)
        # approximate the contribution of this item to the file size
        # (pretty printed items are nested 2 levels deep in the file)
        s = json.dumps(item, indent=indent, ensure_ascii=False)
        if indent:
            s = s.replace('\n', '\n' + ' ' * (2 * indent))
        size += len(s.encode('utf-8')) + 2
        i += 1

    return {'category': category, 'count': len(items), 'data': items}


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--outdir', default='data', help='output directory')
    parser.add_argument('--force', action='store_true', help='overwrite existing files')
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)

    for ic, category in enumerate(CATEGORIES):
        for isz, (size_name, target) in enumerate(SIZES.items()):
            path = os.path.join(args.outdir, f'{category}_{size_name}.json')
            if os.path.exists(path) and not args.force:
                print(f'exists:    {path}')
                continue
            doc = generate(category, target, seed=1000 * ic + isz)
            with open(path, 'w', encoding='utf-8') as f:
                # non-ascii characters are written as UTF-8 (not \uXXXX escapes)
                json.dump(doc, f, indent=INDENT[category], ensure_ascii=False)
            print(f'generated: {path} ({os.path.getsize(path):,} bytes)')


if __name__ == '__main__':
    main()
