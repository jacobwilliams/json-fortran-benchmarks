#!/bin/sh

# Quick tests: parse canada.json once with each library.
# (for the full benchmark suite, see run_benchmarks.py / `pixi run bench`)

set -e

fpm build --profile release

echo 'python tests'

python ./json_test.py
python ./ujson_test.py
python ./rapidjson_test.py

echo 'fortran tests'

fpm run --profile release read_file_test

# fpm run --profile release jsonff_test         # crashes?
fpm run --profile release fson_test
fpm run --profile release tomlf_test
fpm run --profile release rojff_test
fpm run --profile release json_fortran_test
fpm run --profile release jonquil_test
fpm run --profile release fyajl_test   # SAX parser: no tree is built
# jsonf needs -fno-tree-pta with gfortran optimizations (see README)
fpm run --profile release --flag -fno-tree-pta jsonf_test
