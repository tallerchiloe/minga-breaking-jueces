@echo off
chcp 65001 >nul
title La Minga Breaking - servidor (no cerrar)
cd /d "%~dp0"
where py >nul 2>nul && (py -3 server.py & if errorlevel 1 pause & exit /b)
where python >nul 2>nul && (python server.py & if errorlevel 1 pause & exit /b)
echo.
echo  No se encontro Python en este computador.
echo  Instalalo desde https://www.python.org/downloads/ (marca "Add python.exe to PATH")
echo  y vuelve a abrir este archivo.
echo.
pause
