@echo off
echo Testing Gerrit CLI Tool
echo =======================

echo.
echo 1. Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.7 or higher.
    exit /b 1
)

echo.
echo 2. Checking dependencies...
pip list | findstr requests > nul
if errorlevel 1 (
    echo Installing required packages...
    pip install -r requirements.txt
) else (
    echo Dependencies already installed.
)

echo.
echo 3. Testing syntax...
python -m py_compile gerrit.py
if errorlevel 1 (
    echo ERROR: Syntax check failed.
    exit /b 1
) else (
    echo Syntax check passed.
)

echo.
echo 4. Testing help command...
python gerrit.py --help > nul
if errorlevel 1 (
    echo ERROR: Help command failed.
    exit /b 1
) else (
    echo Help command works.
)

echo.
echo 5. Testing subcommand help...
echo Testing projects help...
python gerrit.py projects --help > nul
if errorlevel 1 (
    echo WARNING: projects help failed.
) else (
    echo projects help works.
)

echo Testing changes help...
python gerrit.py changes --help > nul
if errorlevel 1 (
    echo WARNING: changes help failed.
) else (
    echo changes help works.
)

echo Testing accounts help...
python gerrit.py accounts --help > nul
if errorlevel 1 (
    echo WARNING: accounts help failed.
) else (
    echo accounts help works.
)

echo Testing groups help...
python gerrit.py groups --help > nul
if errorlevel 1 (
    echo WARNING: groups help failed.
) else (
    echo groups help works.
)

echo Testing access help...
python gerrit.py access --help > nul
if errorlevel 1 (
    echo WARNING: access help failed.
) else (
    echo access help works.
)

echo Testing config help...
python gerrit.py config --help > nul
if errorlevel 1 (
    echo WARNING: config help failed.
) else (
    echo config help works.
)

echo.
echo 6. Testing argument validation...
echo Testing missing arguments...
python gerrit.py projects 2> nul
if errorlevel 1 (
    echo Argument validation works (correctly rejected missing args).
) else (
    echo WARNING: Missing arguments not rejected.
)

echo.
echo 7. Running automated tests...
python test_gerrit.py
if errorlevel 1 (
    echo WARNING: Some automated tests failed.
) else (
    echo Automated tests passed.
)

echo.
echo =======================
echo Test sequence completed.
echo.
echo Next steps:
echo 1. Set environment variables:
echo    set GERRIT_URL=https://gerrit.example.com
echo    set GERRIT_USER=your-username
echo    set GERRIT_TOKEN=your-token
echo 2. Test with actual Gerrit server
echo 3. Deploy to GitHub
pause