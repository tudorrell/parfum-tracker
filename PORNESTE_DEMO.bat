@echo off
cd /d "%~dp0"
echo Instalez bibliotecile necesare (doar prima data dureaza)...
python -m pip install --quiet --disable-pip-version-check -r requirements.txt
cls
python main.py --demo
pause
