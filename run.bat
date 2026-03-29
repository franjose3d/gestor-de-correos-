@echo off
echo ========================================
echo  Gmail Manager - Iniciando aplicacion
echo ========================================
echo.

REM Verificar si Python esta instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python no esta instalado.
    echo Por favor, instala Python desde https://www.python.org/
    echo.
    pause
    exit /b 1
)

REM Ejecutar la aplicacion
python main.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Hubo un error al ejecutar la aplicacion.
    pause
)
