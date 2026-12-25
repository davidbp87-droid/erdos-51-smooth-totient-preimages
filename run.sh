#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 gen_items.py
g++ -O2 -std=c++17 -o solve solve.cpp
nice -n 10 ./solve
nice -n 10 python3 finalize.py
nice -n 10 python3 verify.py
nice -n 10 python3 alt_verify.py
echo "run.sh PASS"
