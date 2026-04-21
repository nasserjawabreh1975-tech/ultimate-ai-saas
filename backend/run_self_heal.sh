#!/bin/bash
BASE="$(cd "$(dirname "$0")" && pwd)"
export PYTHONPATH=$BASE
cd $BASE
python core/self_heal.py
