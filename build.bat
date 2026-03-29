@echo off
echo ========================================
echo  Gmail Manager - Creando Ejecutable
echo ========================================
echo.

REM Verificar Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python no esta instalado.
    echo Descargalo desde: https://www.python.org/
    pause
    exit /b 1
)

REM Instalar PyInstaller si no esta
python -c "import PyInstaller" >nul 2>&1
if %errorlevel% neq 0 (
    echo [1/3] Instalando PyInstaller...
    pip install pyinstaller
    echo.
)

echo [2/3] Compilando...
echo.

REM Compilar con icono si existe, sin icono si no
if exist icon.ico (
    pyinstaller --onefile --windowed --clean ^
        --name="gmail-manager" ^
        --icon=icon.ico ^
        --version-file=version_info.txt ^
        --add-data "icon.ico;." ^
        main.py
) else (
    pyinstaller --onefile --windowed --clean ^
        --name="gmail-manager" ^
        --version-file=version_info.txt ^
        main.py
)

if %errorlevel% equ 0 (
    echo.
    echo [3/3] Compilacion exitosa!
    echo.
    echo  Ejecutable portable: dist\gmail-manager.exe
    echo.
    echo  Para crear el instalador GmailManager-Setup.exe:
    echo    1. Descarga Inno Setup: https://jrsoftware.org/isinfo.php
    echo    2. Abre installer.iss con Inno Setup
    echo    3. Menu Build ^> Compile
    echo    4. El instalador estara en la carpeta installer\
    echo.
) else (
    echo.
    echo [ERROR] La compilacion fallo.
    echo Verifica que Python y PyInstaller esten instalados correctamente.
    echo.
)

pause
