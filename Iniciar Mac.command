#!/bin/bash
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then python3 server.py; else echo "No se encontró Python 3. Instálalo desde https://www.python.org/downloads/"; fi
read -p "Presiona Enter para cerrar..."
