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

