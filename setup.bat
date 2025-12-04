@echo off
title Instalador del Monitor de Hardware
echo ==============================================
echo Instalando Monitor de Hardware...
echo ==============================================

:: Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Python no está instalado. Descargalo desde https://www.python.org/downloads/
    pause
    exit /b
)

:: Instalar dependencias
echo Instalando dependencias...
pip install -r requirements.txt

:: Verificar si OpenHardwareMonitor está
if not exist "OpenHardwareMonitor\OpenHardwareMonitor.exe" (
    echo Descargando OpenHardwareMonitor...
    powershell -Command "Invoke-WebRequest -Uri 'https://openhardwaremonitor.org/files/openhardwaremonitor-v0.9.6.zip' -OutFile 'ohm.zip'"
    powershell -Command "Expand-Archive ohm.zip -DestinationPath 'OpenHardwareMonitor'"
    del ohm.zip
)

echo Iniciando OpenHardwareMonitor...
start OpenHardwareMonitor\OpenHardwareMonitor.exe

echo Iniciando Monitor de Hardware...
python cpuram.py
pause
