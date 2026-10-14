@echo off
REM Installs every package needed by this project into Python 3.13.
REM Change 3.13 below if you want a different installed Python version.
py -3.13 -m pip install --upgrade pip
py -3.13 -m pip install -r "%~dp0requirements.txt"
echo.
py -3.13 "%~dp0check_setup.py"
pause
