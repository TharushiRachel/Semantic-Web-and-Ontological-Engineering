@echo off
cd /d "%~dp0app"
py -m pip install -r requirements.txt
echo.
echo Open http://127.0.0.1:5050 in your browser.
echo.
py app.py
pause
