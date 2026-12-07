@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul && (py -3 server.py & goto fin)
where python >nul 2>nul && (python server.py & goto fin)
echo.
echo  No se encontro Python en este computador.
echo  Instalalo desde https://www.python.org/downloads/ (marca "Add Python to PATH")
echo  y vuelve a abrir este archivo.
echo.
:fin
pause
