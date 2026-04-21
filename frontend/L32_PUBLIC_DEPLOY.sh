#!/bin/bash
set -e

BASE="$HOME/ultimate_ai_company"
BACK="$BASE/backend"
FRONT="$BASE/frontend"

echo "🌍 BUILD L32 PUBLIC DEPLOY..."

########################################
# 1. PREP BACKEND FOR DEPLOY
########################################
cat > $BACK/Procfile << 'PROC'
web: gunicorn api.app:app --bind 0.0.0.0:$PORT
PROC

########################################
# 2. FIX REQUIREMENTS
########################################
pip install gunicorn

########################################
# 3. CREATE RENDER CONFIG
########################################
cat > $BACK/render.yaml << 'YAML'
services:
  - type: web
    name: ai-saas-backend
    env: python
    buildCommand: "pip install -r requirements.txt"
    startCommand: "gunicorn api.app:app --bind 0.0.0.0:$PORT"
    envVars:
      - key: PYTHON_VERSION
        value: 3.11
YAML

########################################
# 4. FRONTEND BUILD
########################################
cd $FRONT
npm run build

########################################
# DONE
########################################
echo "✅ L32 READY"
echo ""
echo "🚀 NEXT STEPS:"
echo "1. Push project to GitHub"
echo "2. Go to https://render.com"
echo "3. Create new Web Service"
echo "4. Select backend folder"
echo ""
echo "🎯 AFTER DEPLOY:"
echo "Change frontend API to your live URL"
