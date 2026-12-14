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

