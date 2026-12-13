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
Python [json](https://docs.python.org/3/library/json.html) | Python 3.15.3
Python [ujson](https://github.com/ultrajson/ultrajson) | 6.1.0
Python [rapidjson](https://github.com/python-rapidjson/python-rapidjson) | 1.26

`json-fortran (C strtod)` is json-fortran using the `string_to_real_mode=2` option, which uses `strtod` from the C standard library to convert strings to reals.

toml-f doesn't have its own JSON reader, so we use the JSON lexer from the toml-f test suite (`src/json_lexer.f90`). jonquil is the official JSON frontend for toml-f.

## Usage

Everything runs in a [pixi](https://pixi.sh) environment, which provides gfortran, fpm and Python:

```
pixi run build      # compile everything (fpm build --profile release)
pixi run test       # quick tests: parse canada.json once with each library
pixi run generate   # generate the benchmark JSON files in data/
pixi run bench      # run the full benchmark suite (generates the files if necessary)
```

The full suite takes about 3.5 minutes. The `run_benchmarks.py` script has options to run a subset, e.g.:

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
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 345.0 µs | 72.0 µs | 166.0 µs | 135.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 193.0 µs | 72.0 µs | 157.0 µs | 126.0 µs
[jsonf](https://github.com/JeffIrwin/jsonf) | 298.0 µs | 72.0 µs | 229.0 µs | 191.0 µs
[toml-f](https://github.com/toml-f/toml-f) | 514.0 µs | 792.0 µs | 375.0 µs | 270.0 µs
[rojff](https://gitlab.com/everythingfunctional/rojff) | 1.31 ms | 811.0 µs | 520.0 µs | 413.0 µs
[jonquil](https://github.com/toml-f/jonquil) | 414.0 µs | 757.0 µs | 322.0 µs | 236.0 µs
[fson](https://github.com/josephalevin/fson) | 4.01 ms | 885.0 µs | 981.0 µs | 937.0 µs
Python json | 94.5 µs | 31.2 µs | 31.5 µs | 25.6 µs
Python ujson | 47.0 µs | 30.3 µs | 25.8 µs | 23.5 µs
Python rapidjson | 136.5 µs | 46.5 µs | 43.6 µs | 36.0 µs

#### Medium files

Library | canada (2.3 MB) | numeric (1.0 MB) | strings (1.0 MB) | records (1.0 MB) | nested (1.0 MB)
--- | ---: | ---: | ---: | ---: | ---:
read file to a string (baseline) | 103.0 µs | 33.0 µs | 33.0 µs | 33.0 µs | 32.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 52.54 ms | 23.19 ms | 5.95 ms | 15.85 ms | 12.61 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 27.37 ms | 12.46 ms | 6.00 ms | 14.99 ms | 11.38 ms
[jsonf](https://github.com/JeffIrwin/jsonf) | 47.02 ms | 19.79 ms | 5.89 ms | 22.64 ms | 18.28 ms
[toml-f](https://github.com/toml-f/toml-f) | 85.99 ms | 36.98 ms | 76.64 ms | 35.52 ms | 26.44 ms
[rojff](https://gitlab.com/everythingfunctional/rojff) | 188.66 ms | 86.96 ms | 75.55 ms | 48.47 ms | 38.49 ms
[jonquil](https://github.com/toml-f/jonquil) | 346.81 ms | 29.84 ms | 74.00 ms | 32.37 ms | 25.32 ms
[fson](https://github.com/josephalevin/fson) | 600.14 ms | 261.56 ms | 81.74 ms | 94.88 ms | 86.59 ms
Python json | 13.41 ms | 5.79 ms | 2.54 ms | 2.41 ms | 2.78 ms
Python ujson | 5.96 ms | 2.80 ms | 2.53 ms | 1.86 ms | 2.27 ms
Python rapidjson | 19.71 ms | 8.79 ms | 3.61 ms | 3.26 ms | 3.49 ms

#### Large files

Library | numeric (20.0 MB) | strings (20.0 MB) | records (20.1 MB) | nested (20.1 MB)
--- | ---: | ---: | ---: | ---:
read file to a string (baseline) | 890.0 µs | 925.0 µs | 907.0 µs | 900.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 471.63 ms | 121.62 ms | 329.51 ms | 263.08 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 251.90 ms | 123.22 ms | 332.05 ms | 237.03 ms
[jsonf](https://github.com/JeffIrwin/jsonf) | 399.24 ms | 125.66 ms | 466.01 ms | 377.63 ms
[toml-f](https://github.com/toml-f/toml-f) | 743.43 ms | 1.53 s | 725.28 ms | 534.39 ms
[rojff](https://gitlab.com/everythingfunctional/rojff) | 1.73 s | 1.55 s | 980.01 ms | 775.04 ms
[jonquil](https://github.com/toml-f/jonquil) | 638.99 ms | 1.84 s | 1.36 s | 1.51 s
[fson](https://github.com/josephalevin/fson) | 5.37 s | 1.62 s | 1.93 s | 1.74 s
Python json | 125.41 ms | 53.58 ms | 56.70 ms | 65.60 ms
Python ujson | 62.26 ms | 64.37 ms | 44.21 ms | 51.39 ms
Python rapidjson | 186.23 ms | 77.44 ms | 73.77 ms | 78.99 ms

#### Throughput on the large files (MB/s, higher is better)

Library | numeric | strings | records | nested
--- | ---: | ---: | ---: | ---:
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 42.4 | 164.4 | 61.0 | 76.5
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 79.4 | 162.3 | 60.6 | 84.9
[jsonf](https://github.com/JeffIrwin/jsonf) | 50.1 | 159.2 | 43.2 | 53.3
[toml-f](https://github.com/toml-f/toml-f) | 26.9 | 13.1 | 27.7 | 37.7
[rojff](https://gitlab.com/everythingfunctional/rojff) | 11.6 | 12.9 | 20.5 | 26.0
[jonquil](https://github.com/toml-f/jonquil) | 31.3 | 10.9 | 14.7 | 13.4
[fson](https://github.com/josephalevin/fson) | 3.7 | 12.4 | 10.4 | 11.5
Python json | 159.5 | 373.3 | 354.7 | 306.9
Python ujson | 321.3 | 310.7 | 454.9 | 391.8
Python rapidjson | 107.4 | 258.3 | 272.6 | 254.9

### Observations

* json-fortran (with the C `strtod` option) and jsonf are the fastest Fortran parsers in every category. json-fortran is faster on the structured `records`/`nested` files. jsonf is faster than json-fortran's default (Fortran) string-to-real mode on number-heavy files.
* Number parsing is the main cost for the Fortran parsers. Switching json-fortran from Fortran `read` to C `strtod` almost halves the time on `numeric` and `canada`.
* String handling separates the parsers into two groups. json-fortran and jsonf take ~6 ms per MB of string data. toml-f, jonquil, rojff and fson take 75–80 ms, which is more than 10x slower.
* jonquil is much slower on `canada.json` (347 ms) than on the similar `numeric` file (30 ms per MB). `canada.json` contains a few very long arrays, which suggests that jonquil's array building scales poorly with array length.
* fson is the slowest parser overall. It reads the file one character at a time with formatted I/O.
* The fastest Fortran parsers are still 2–4x slower than Python's C-based parsers on numbers and strings, and 4–7x slower on the `records`/`nested` files.

### Notes

* **jsonf with gfortran optimizations:** jsonf declares the `nptr` argument of its `strtod` interface without the `target` attribute. Then it compares the returned `endptr` against `c_loc` of the passed buffer. At `-O2`/`-O3`, gfortran assumes the buffer doesn't escape and folds that comparison to false, so *every* float fails to parse with `bad floating-point number format`. As a workaround, the jsonf tests here are built with the extra flag `-fno-tree-pta`. The proper fix is to add `target` to `nptr` in jsonf.
* **toml-f / jonquil JSON conformance:** the toml-f JSON lexer and jonquil reject the valid JSON escapes `\uXXXX` and `\/`. They only accept `\b \t \n \f \r \" \\`. That's why the `strings` files use raw UTF-8 instead of `\u` escapes. Every other parser here accepts both.
* `system_clock` on gfortran/macOS has 1 µs resolution, so very short Fortran times are quantized to whole microseconds.
* fson calls `exit(1)` on a parse error rather than returning an error status.

## See also
 * [JSON](https://degenerateconic.com/json.html) [degenerateconic.com]
