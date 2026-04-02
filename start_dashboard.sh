#!/bin/bash

echo "🚀 Iniciando Hotmart Spy Dashboard..."
echo "=================================================="
echo ""
echo "Dashboard disponible en:"
echo "  🌐 http://localhost:8501"
echo ""
echo "Para detenerlo: Presiona CTRL+C"
echo "=================================================="
echo ""

cd "$(dirname "$0")"
streamlit run dashboard/app.py --logger.level=error --client.showErrorDetails=false
