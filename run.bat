@echo off
echo Searching for Python...
where python >nul 2>&1
if %errorlevel% equ 0 (
    echo Python found in PATH!
    goto :install
)

where py >nul 2>&1
if %errorlevel% equ 0 (
    echo Python launcher found!
    goto :install_py
)

echo.
echo Python not found in PATH.
echo.
echo Please try one of these:
echo 1. Close and reopen this terminal/PowerShell window
echo 2. Restart Cursor
echo 3. Or manually locate Python and add it to PATH
echo.
echo Trying common Python locations...
echo.

if exist "C:\Python*\python.exe" (
    echo Found Python in C:\Python*\
    C:\Python*\python.exe -m pip install -r requirements.txt
    cd backend
    C:\Python*\python.exe app.py
    goto :end
)

if exist "%LOCALAPPDATA%\Programs\Python\Python*\python.exe" (
    echo Found Python in AppData\Local\Programs\Python\
    "%LOCALAPPDATA%\Programs\Python\Python*\python.exe" -m pip install -r requirements.txt
    cd backend
    "%LOCALAPPDATA%\Programs\Python\Python*\python.exe" app.py
    goto :end
)

echo Could not find Python automatically.
echo Please install Python from https://www.python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation.
pause
goto :end

:install
python -m pip install -r requirements.txt
cd backend
python app.py
goto :end

:install_py
py -m pip install -r requirements.txt
cd backend
py app.py
goto :end

:end

