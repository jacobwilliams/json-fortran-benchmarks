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

`json-fortran (C strtod)` is json-fortran using the `string_to_real_mode=2` option, which uses `strtod` from the C standard library to convert strings to reals. The two `(read file + parse string)` variants read the whole file into a string and parse it with `deserialize`, instead of using `load` (both steps are timed).

toml-f doesn't have its own JSON reader, so we use the JSON lexer from the toml-f test suite (`src/json_lexer.f90`). jonquil is the official JSON frontend for toml-f.

fyajl is different from the others: it is a streaming (SAX-style) parser that calls application callbacks for each JSON event, and never builds a JSON tree. The benchmark callbacks ([app/fyajl_callbacks.f90](app/fyajl_callbacks.f90)) only count the events. It is benchmarked twice: reading the file with its `parse_unit` routine, and reading the whole file into a string and parsing it with `parse_string`. So the fyajl times cover tokenizing, validation and value conversion, but not building a data structure, which all the other libraries do.

## Usage

Everything runs in a [pixi](https://pixi.sh) environment, which provides gfortran, fpm and Python:

```
pixi run build      # compile everything (fpm build --profile release)
pixi run test       # quick tests: parse canada.json once with each library
pixi run generate   # generate the benchmark JSON files in data/
pixi run bench      # run the full benchmark suite (generates the files if necessary)
```

The full suite takes about 5 minutes. The `run_benchmarks.py` script has options to run a subset, e.g.:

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

Each library is timed through its own load-from-file routine, so how it reads the file counts toward its time:

Library | How the file is read
--- | ---
json-fortran (`load`) | Unformatted stream, in 256-byte chunks
json-fortran (read file + parse string) | Whole file with one `read`, then `deserialize`
jsonf, toml-f, jonquil | Whole file with one `read`, then parse the string
rojff | Formatted, non-advancing `read`s into a buffer
fson | Formatted `read` of one character at a time
fyajl (`parse_unit`) | Unformatted stream, one `read` per byte
fyajl (read file + parse string) | Whole file with one `read`, then `parse_string`

## Results

Run on an Apple M5 MacBook Pro (macOS 27.0) with gfortran 16.2.0 (`fpm --profile release`, i.e. `-O3`) and Python 3.15.3. Lower is better.

#### Small files

Library | numeric (16 KB) | strings (11 KB) | records (11 KB) | nested (11 KB)
--- | ---: | ---: | ---: | ---:
read file to a string (baseline) | 12.0 µs | 12.0 µs | 12.0 µs | 12.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 344.0 µs | 70.0 µs | 165.0 µs | 136.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 192.0 µs | 71.0 µs | 160.0 µs | 136.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) (read file + parse string) | 334.0 µs | 66.0 µs | 160.0 µs | 129.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod, read file + parse string) | 185.0 µs | 67.0 µs | 149.0 µs | 119.0 µs
[jsonf](https://github.com/JeffIrwin/jsonf) | 295.0 µs | 71.0 µs | 231.0 µs | 190.0 µs
[toml-f](https://github.com/toml-f/toml-f) | 511.0 µs | 791.0 µs | 377.0 µs | 271.0 µs
[rojff](https://gitlab.com/everythingfunctional/rojff) | 1.30 ms | 803.0 µs | 507.0 µs | 416.0 µs
[jonquil](https://github.com/toml-f/jonquil) | 415.0 µs | 760.0 µs | 329.0 µs | 235.0 µs
[fson](https://github.com/josephalevin/fson) | 3.92 ms | 881.0 µs | 972.0 µs | 931.0 µs
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 743.0 µs | 373.0 µs | 365.0 µs | 389.0 µs
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree, read file + parse string) | 343.5 µs | 87.0 µs | 98.0 µs | 96.0 µs
Python json | 96.7 µs | 30.3 µs | 31.6 µs | 25.7 µs
Python ujson | 46.5 µs | 30.1 µs | 25.9 µs | 23.4 µs
Python rapidjson | 138.2 µs | 46.6 µs | 43.0 µs | 35.9 µs

#### Medium files

Library | canada (2.3 MB) | numeric (1.0 MB) | strings (1.0 MB) | records (1.0 MB) | nested (1.0 MB)
--- | ---: | ---: | ---: | ---: | ---:
read file to a string (baseline) | 100.0 µs | 32.0 µs | 32.0 µs | 32.0 µs | 33.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 50.25 ms | 23.04 ms | 5.90 ms | 16.61 ms | 12.68 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 27.10 ms | 12.46 ms | 5.91 ms | 14.89 ms | 11.53 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (read file + parse string) | 49.77 ms | 22.33 ms | 5.63 ms | 15.37 ms | 11.96 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod, read file + parse string) | 25.83 ms | 11.94 ms | 5.58 ms | 14.24 ms | 10.91 ms
[jsonf](https://github.com/JeffIrwin/jsonf) | 45.94 ms | 19.62 ms | 5.97 ms | 22.61 ms | 17.93 ms
[toml-f](https://github.com/toml-f/toml-f) | 86.61 ms | 37.10 ms | 73.96 ms | 36.60 ms | 26.60 ms
[rojff](https://gitlab.com/everythingfunctional/rojff) | 203.14 ms | 86.38 ms | 76.12 ms | 48.42 ms | 38.08 ms
[jonquil](https://github.com/toml-f/jonquil) | 333.49 ms | 30.03 ms | 75.59 ms | 33.46 ms | 25.28 ms
[fson](https://github.com/josephalevin/fson) | 595.69 ms | 268.51 ms | 81.25 ms | 94.02 ms | 86.31 ms
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 105.65 ms | 48.66 ms | 32.82 ms | 34.59 ms | 34.62 ms
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree, read file + parse string) | 48.29 ms | 21.87 ms | 7.23 ms | 8.77 ms | 8.12 ms
Python json | 13.59 ms | 5.88 ms | 2.55 ms | 2.35 ms | 2.83 ms
Python ujson | 6.05 ms | 2.82 ms | 2.49 ms | 1.90 ms | 2.32 ms
Python rapidjson | 19.79 ms | 8.53 ms | 3.60 ms | 3.28 ms | 3.53 ms

#### Large files

Library | numeric (20.0 MB) | strings (20.0 MB) | records (20.1 MB) | nested (20.1 MB)
--- | ---: | ---: | ---: | ---:
read file to a string (baseline) | 917.0 µs | 909.0 µs | 931.0 µs | 917.0 µs
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 470.89 ms | 121.81 ms | 342.57 ms | 266.41 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 260.00 ms | 124.10 ms | 306.58 ms | 243.70 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (read file + parse string) | 465.17 ms | 119.08 ms | 320.07 ms | 267.15 ms
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod, read file + parse string) | 249.17 ms | 118.68 ms | 294.46 ms | 226.92 ms
[jsonf](https://github.com/JeffIrwin/jsonf) | 404.98 ms | 127.09 ms | 471.30 ms | 381.82 ms
[toml-f](https://github.com/toml-f/toml-f) | 757.55 ms | 1.56 s | 731.40 ms | 540.13 ms
[rojff](https://gitlab.com/everythingfunctional/rojff) | 1.75 s | 1.60 s | 1.01 s | 799.64 ms
[jonquil](https://github.com/toml-f/jonquil) | 631.04 ms | 1.87 s | 1.38 s | 1.51 s
[fson](https://github.com/josephalevin/fson) | 5.41 s | 1.63 s | 1.89 s | 1.77 s
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 1.03 s | 660.35 ms | 689.47 ms | 691.59 ms
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree, read file + parse string) | 436.20 ms | 143.40 ms | 177.92 ms | 162.25 ms
Python json | 123.82 ms | 56.77 ms | 57.29 ms | 67.23 ms
Python ujson | 63.48 ms | 64.79 ms | 44.59 ms | 52.22 ms
Python rapidjson | 183.41 ms | 79.73 ms | 77.49 ms | 81.29 ms

#### Throughput on the large files (MB/s, higher is better)

Library | numeric | strings | records | nested
--- | ---: | ---: | ---: | ---:
[json-fortran](https://github.com/jacobwilliams/json-fortran) | 42.5 | 164.2 | 58.7 | 75.6
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod) | 76.9 | 161.2 | 65.6 | 82.6
[json-fortran](https://github.com/jacobwilliams/json-fortran) (read file + parse string) | 43.0 | 167.9 | 62.8 | 75.4
[json-fortran](https://github.com/jacobwilliams/json-fortran) (C strtod, read file + parse string) | 80.3 | 168.5 | 68.3 | 88.7
[jsonf](https://github.com/JeffIrwin/jsonf) | 49.4 | 157.4 | 42.7 | 52.7
[toml-f](https://github.com/toml-f/toml-f) | 26.4 | 12.8 | 27.5 | 37.3
[rojff](https://gitlab.com/everythingfunctional/rojff) | 11.4 | 12.5 | 19.8 | 25.2
[jonquil](https://github.com/toml-f/jonquil) | 31.7 | 10.7 | 14.6 | 13.4
[fson](https://github.com/josephalevin/fson) | 3.7 | 12.2 | 10.6 | 11.4
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree) | 19.4 | 30.3 | 29.2 | 29.1
[fyajl](https://github.com/nncarlson/fyajl) (SAX, no tree, read file + parse string) | 45.9 | 139.5 | 113.0 | 124.1
Python json | 161.5 | 352.3 | 351.0 | 299.5
Python ujson | 315.0 | 308.7 | 451.0 | 385.5
Python rapidjson | 109.0 | 250.8 | 259.5 | 247.7

### Observations

* Among the parsers that build a JSON tree, json-fortran (with the C `strtod` option) and jsonf are the fastest in every category. json-fortran is faster on the structured `records`/`nested` files. jsonf is faster than json-fortran's default (Fortran) string-to-real mode on number-heavy files.
* Number parsing is the main cost for the Fortran parsers. Switching json-fortran from Fortran `read` to C `strtod` almost halves the time on `numeric` and `canada`.
* Reading the whole file into a string before parsing makes json-fortran only 0–8% faster, because its default 256-byte chunked reading is already cheap.
* String handling separates the parsers into two groups. json-fortran and jsonf take ~6 ms per MB of string data. toml-f, jonquil, rojff and fson take ~75–80 ms, which is more than 10x slower.
* jonquil is much slower on `canada.json` (333 ms) than on the similar `numeric` file (30 ms per MB). `canada.json` contains a few very long arrays, which suggests that jonquil's array building scales poorly with array length.
* fson is the slowest parser overall. It reads the file one character at a time with formatted I/O.
* fyajl doesn't build a tree, so it should be fast, but with its `parse_unit` file reader it only manages ~20–30 MB/s, 1.5–6x slower than json-fortran and jsonf. Profiling shows why:
  * 57–73% of the time is spent in `parse_unit` reading the file one byte per `read` statement, each a full gfortran I/O call with locking. Reading the whole file into a string and calling `parse_string` instead makes fyajl 2.4–4.6x faster. That makes it the fastest Fortran parser on `records` and `nested` (1.2–1.7x faster than json-fortran). It's 20–30% slower than json-fortran on `strings`, and about the same as json-fortran's default number mode on `numeric`.
  * Numbers are converted with an internal `read` that also saves and restores the IEEE floating-point status for each number. That is 62% of the `parse_string` time on `numeric`.
  * For its error messages, fyajl tracks the line and column of every byte, keeps a history of recent bytes, and saves an excerpt of every token longer than 64 bytes. That is 26% of the `parse_string` time on `strings`. In return, its error messages are detailed and include source locations, and it validates UTF-8 by default.
* The fastest tree-building Fortran parsers are still 1.5–4x slower than Python's C-based parsers on numbers and strings, and 3–7x slower on the `records`/`nested` files.

### Notes

* **jsonf with gfortran optimizations:** jsonf declares the `nptr` argument of its `strtod` interface without the `target` attribute. Then it compares the returned `endptr` against `c_loc` of the passed buffer. At `-O2`/`-O3`, gfortran assumes the buffer doesn't escape and folds that comparison to false, so *every* float fails to parse with `bad floating-point number format`. As a workaround, the jsonf tests here are built with the extra flag `-fno-tree-pta`. The proper fix is to add `target` to `nptr` in jsonf.
* **toml-f / jonquil JSON conformance:** the toml-f JSON lexer and jonquil reject the valid JSON escapes `\uXXXX` and `\/`. They only accept `\b \t \n \f \r \" \\`. That's why the `strings` files use raw UTF-8 instead of `\u` escapes. Every other parser here accepts both.
* `system_clock` on gfortran/macOS has 1 µs resolution, so very short Fortran times are quantized to whole microseconds.
* fson calls `exit(1)` on a parse error rather than returning an error status.

## See also
 * [JSON](https://degenerateconic.com/json.html) [degenerateconic.com]
