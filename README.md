# json-fortran-benchmarks
Benchmarks for JSON Fortran parsers. Also comparison to Python.

## Libraries tested

Library | Version
--- | ---
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 10.0.0
[jsonf](https://github.com/JeffIrwin/jsonf) | `9e25135` (no tagged releases)
[toml-f](https://github.com/toml-f/toml-f) | v0.5.2
[rojff](https://gitlab.com/everythingfunctional/rojff) | v2.0.3
[jonquil](https://github.com/toml-f/jonquil) | v0.3.2
[fson](https://github.com/josephalevin/fson) | v1.0.5 (included in `src/fson.f90`)
[fyajl](https://github.com/nncarlson/fyajl) | v2.0
Python [json](https://docs.python.org/3/library/json.html) | Python 3.15.3
Python [ujson](https://github.com/ultrajson/ultrajson) | 6.1.0
Python [rapidjson](https://github.com/python-rapidjson/python-rapidjson) | 1.26

`json-fortran (C strtod)` is json-fortran using the `string_to_real_mode=2` option, which uses `strtod` from the C standard library to convert strings to reals.

toml-f doesn't have its own JSON reader, so we use the JSON lexer from the toml-f test suite (`src/json_lexer.f90`). jonquil is the official JSON frontend for toml-f.

fyajl is different from the others: it is a streaming (SAX-style) parser that calls application callbacks for each JSON event, and never builds a JSON tree. The benchmark callbacks ([app/fyajl_callbacks.f90](app/fyajl_callbacks.f90)) only count the events. So the fyajl times cover tokenizing, validation and value conversion, but not building a data structure, which all the other libraries do.

## Usage

Everything runs in a [pixi](https://pixi.sh) environment, which provides gfortran, fpm and Python:

```
pixi run build      # compile everything (fpm build --profile release)
pixi run test       # quick tests: parse canada.json once with each library
pixi run generate   # generate the benchmark JSON files in data/
pixi run bench      # run the full benchmark suite (generates the files if necessary)
```

The full suite takes about 4 minutes. The `run_benchmarks.py` script has options to run a subset, e.g.:

```
pixi run python run_benchmarks.py --sizes small,medium --libs json_fortran,jsonf --min-time 0.5
```

The results are written to `results/results.md` and `results/results.json`.

## The benchmark suite

The suite parses `canada.json` plus 12 generated files ([generate_benchmark_files.py](generate_benchmark_files.py)). There are four categories, each in three sizes: small (~10 KB), medium (~1 MB) and large (~20 MB). The generated files are deterministic (fixed random seeds).

Category | Description
--- | ---
`canada` | [canada.json](canada.json): a real-world GeoJSON file of coordinate arrays (2.3 MB, compact). Includes some very long arrays.
`numeric` | Number-heavy and flat: features with arrays of `[x, y, z]` coordinates, all full-precision floats (compact).
`strings` | String-heavy: long text strings with escapes (`\n`, `\t`, `\r`, `\"`, `\\`) and non-ASCII UTF-8 characters (compact).
`records` | Typical "API response" records with mixed types: ints, floats, strings, bools, nulls, and small nested objects/arrays. About 3 levels deep, pretty printed.
`nested` | Random, deeply nested (up to 10 levels) mixed objects and arrays with random keys, from [generate_json.py](generate_json.py). Pretty printed.

Each parser runs on each file in a separate process ([app/bench_*.f90](app/) for Fortran, [bench_python.py](bench_python.py) for Python). Each parse is repeated until it has run at least 3 times and for at least 1 second in total, and the **median** time is reported. Each timing covers loading the file from disk and parsing it into the library's in-memory structure. It excludes initialization and freeing the structure afterwards. The `read file to a string` row is a baseline: it only reads the file into a `character(len=:),allocatable` string.

## Results

Run on an Apple M5 MacBook Pro (macOS 27.0) with gfortran 16.2.0 (`fpm --profile release`, i.e. `-O3`) and Python 3.15.3. Lower is better.

#### Small files

Library | numeric (16 KB) | strings (11 KB) | records (11 KB) | nested (11 KB)
--- | ---: | ---: | ---: | ---:
read file to a string (baseline) | 12.0 µs | 12.0 µs | 12.0 µs | 12.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 345.0 µs | 72.0 µs | 167.0 µs | 136.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 193.0 µs | 71.0 µs | 166.0 µs | 125.0 µs
[jsonf](https://github.com/JeffIrwin/jsonf) | 296.0 µs | 72.0 µs | 230.0 µs | 189.0 µs
[toml-f](https://github.com/toml-f/toml-f) | 509.0 µs | 779.0 µs | 376.0 µs | 270.0 µs
[rojff](https://gitlab.com/everythingfunctional/rojff) | 1.31 ms | 801.0 µs | 514.0 µs | 412.0 µs
[jonquil](https://github.com/toml-f/jonquil) | 418.0 µs | 759.0 µs | 327.0 µs | 235.0 µs
[fson](https://github.com/josephalevin/fson) | 4.00 ms | 890.0 µs | 989.0 µs | 943.0 µs
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 765.0 µs | 370.0 µs | 378.0 µs | 389.0 µs
Python json | 95.7 µs | 30.2 µs | 30.9 µs | 25.8 µs
Python ujson | 47.1 µs | 30.1 µs | 25.9 µs | 23.4 µs
Python rapidjson | 136.0 µs | 46.6 µs | 44.0 µs | 35.9 µs

#### Medium files

Library | canada (2.3 MB) | numeric (1.0 MB) | strings (1.0 MB) | records (1.0 MB) | nested (1.0 MB)
--- | ---: | ---: | ---: | ---: | ---:
read file to a string (baseline) | 104.0 µs | 33.0 µs | 33.0 µs | 32.0 µs | 32.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 54.49 ms | 23.14 ms | 5.78 ms | 15.98 ms | 12.69 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 27.33 ms | 12.54 ms | 5.74 ms | 14.86 ms | 11.41 ms
[jsonf](https://github.com/JeffIrwin/jsonf) | 46.25 ms | 19.58 ms | 6.00 ms | 22.56 ms | 17.94 ms
[toml-f](https://github.com/toml-f/toml-f) | 85.84 ms | 37.15 ms | 74.56 ms | 36.56 ms | 26.76 ms
[rojff](https://gitlab.com/everythingfunctional/rojff) | 190.87 ms | 85.75 ms | 76.63 ms | 50.10 ms | 38.79 ms
[jonquil](https://github.com/toml-f/jonquil) | 344.64 ms | 30.15 ms | 73.66 ms | 34.91 ms | 25.01 ms
[fson](https://github.com/josephalevin/fson) | 612.40 ms | 270.46 ms | 82.50 ms | 93.26 ms | 88.07 ms
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 117.94 ms | 49.43 ms | 33.29 ms | 35.07 ms | 35.07 ms
Python json | 13.35 ms | 5.92 ms | 2.51 ms | 2.40 ms | 2.99 ms
Python ujson | 6.20 ms | 2.87 ms | 2.71 ms | 1.90 ms | 2.33 ms
Python rapidjson | 20.80 ms | 8.51 ms | 3.50 ms | 3.36 ms | 3.67 ms

#### Large files

Library | numeric (20.0 MB) | strings (20.0 MB) | records (20.1 MB) | nested (20.1 MB)
--- | ---: | ---: | ---: | ---:
read file to a string (baseline) | 957.0 µs | 906.0 µs | 942.0 µs | 917.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 493.89 ms | 124.07 ms | 343.09 ms | 268.88 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 254.66 ms | 121.64 ms | 307.60 ms | 241.88 ms
[jsonf](https://github.com/JeffIrwin/jsonf) | 424.76 ms | 137.83 ms | 481.17 ms | 383.94 ms
[toml-f](https://github.com/toml-f/toml-f) | 757.34 ms | 1.61 s | 738.55 ms | 557.45 ms
[rojff](https://gitlab.com/everythingfunctional/rojff) | 1.86 s | 1.59 s | 1.01 s | 792.53 ms
[jonquil](https://github.com/toml-f/jonquil) | 628.78 ms | 1.88 s | 1.38 s | 1.53 s
[fson](https://github.com/josephalevin/fson) | 5.48 s | 1.65 s | 1.90 s | 1.75 s
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 964.42 ms | 687.02 ms | 708.38 ms | 705.44 ms
Python json | 124.98 ms | 59.38 ms | 58.51 ms | 68.75 ms
Python ujson | 62.15 ms | 64.61 ms | 45.23 ms | 53.33 ms
Python rapidjson | 188.52 ms | 80.66 ms | 74.71 ms | 81.77 ms

#### Throughput on the large files (MB/s, higher is better)

Library | numeric | strings | records | nested
--- | ---: | ---: | ---: | ---:
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 40.5 | 161.2 | 58.6 | 74.9
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 78.5 | 164.4 | 65.4 | 83.2
[jsonf](https://github.com/JeffIrwin/jsonf) | 47.1 | 145.1 | 41.8 | 52.4
[toml-f](https://github.com/toml-f/toml-f) | 26.4 | 12.4 | 27.2 | 36.1
[rojff](https://gitlab.com/everythingfunctional/rojff) | 10.7 | 12.6 | 19.9 | 25.4
[jonquil](https://github.com/toml-f/jonquil) | 31.8 | 10.7 | 14.6 | 13.2
[fson](https://github.com/josephalevin/fson) | 3.6 | 12.1 | 10.6 | 11.5
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 20.7 | 29.1 | 28.4 | 28.5
Python json | 160.0 | 336.8 | 343.7 | 292.8
Python ujson | 321.8 | 309.5 | 444.6 | 377.5
Python rapidjson | 106.1 | 248.0 | 269.2 | 246.2

### Observations

* json-fortran (with the C `strtod` option) and jsonf are the fastest Fortran parsers in every category. json-fortran is faster on the structured `records`/`nested` files. jsonf is faster than json-fortran's default (Fortran) string-to-real mode on number-heavy files.
* Number parsing is the main cost for the Fortran parsers. Switching json-fortran from Fortran `read` to C `strtod` almost halves the time on `numeric` and `canada`.
* String handling separates the parsers into two groups. json-fortran and jsonf take ~6 ms per MB of string data. toml-f, jonquil, rojff and fson take ~75–80 ms, which is more than 10x slower.
* jonquil is much slower on `canada.json` (345 ms) than on the similar `numeric` file (30 ms per MB). `canada.json` contains a few very long arrays, which suggests that jonquil's array building scales poorly with array length.
* fson is the slowest parser overall. It reads the file one character at a time with formatted I/O.
* fyajl runs at a steady ~30 MB/s on every kind of file (~20 MB/s on the number-heavy files, which it converts with Fortran internal `read`). Even though it doesn't build a tree, it is 1.5–5.5x slower than json-fortran and jsonf. Compared with the other tree-building parsers, it is 2–3x faster on strings, and in the same range as toml-f on the structured files. It validates UTF-8 by default and gives detailed error messages with source locations.
* The fastest Fortran parsers are still 1.5–4x slower than Python's C-based parsers on numbers and strings, and 3–7x slower on the `records`/`nested` files.

### Notes

* **jsonf with gfortran optimizations:** jsonf declares the `nptr` argument of its `strtod` interface without the `target` attribute. Then it compares the returned `endptr` against `c_loc` of the passed buffer. At `-O2`/`-O3`, gfortran assumes the buffer doesn't escape and folds that comparison to false, so *every* float fails to parse with `bad floating-point number format`. As a workaround, the jsonf tests here are built with the extra flag `-fno-tree-pta`. The proper fix is to add `target` to `nptr` in jsonf.
* **toml-f / jonquil JSON conformance:** the toml-f JSON lexer and jonquil reject the valid JSON escapes `\uXXXX` and `\/`. They only accept `\b \t \n \f \r \" \\`. That's why the `strings` files use raw UTF-8 instead of `\u` escapes. Every other parser here accepts both.
* `system_clock` on gfortran/macOS has 1 µs resolution, so very short Fortran times are quantized to whole microseconds.
* fson calls `exit(1)` on a parse error rather than returning an error status.

## See also
 * [JSON](https://degenerateconic.com/json.html) [degenerateconic.com]
