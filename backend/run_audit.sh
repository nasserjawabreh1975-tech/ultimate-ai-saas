#!/bin/bash
BASE="$(cd "$(dirname "$0")" && pwd)"

export PYTHONPATH=$BASE

cd $BASE
python audit/run_all.py
