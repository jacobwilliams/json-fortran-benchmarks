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

