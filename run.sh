#!/bin/bash

cd ~/ultimate_ai_company/backend
export PYTHONPATH=$(pwd)

pip install -r requirements.txt

pkill -f api.app >/dev/null 2>&1 || true
pkill -f worker.py >/dev/null 2>&1 || true

mkdir -p logs

echo "🚀 START API"
nohup python -m api.app > logs/api.log 2>&1 &

echo "⚙️ START WORKER"
nohup python workers/worker.py > logs/worker.log 2>&1 &

echo "✅ SYSTEM LIVE: http://localhost:8000"
