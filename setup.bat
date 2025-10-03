@echo off
setlocal

REM --- Step 1: Create a virtual environment ---
echo Creating virtual environment...
python -m venv .venv
if %errorlevel% neq 0 (
    echo ERROR: Failed to create virtual environment. Make sure Python is installed and in your PATH.
    goto :end
)
echo Virtual environment created.

REM --- Step 2: Activate the virtual environment ---
echo Activating virtual environment...
call .venv\Scripts\activate
if %errorlevel% neq 0 (
    echo ERROR: Failed to activate virtual environment.
    goto :end
)
echo Virtual environment activated.

REM --- Step 3: Upgrade pip within the virtual environment ---
REM This is the most common point of failure due to file locks on Windows.
echo Upgrading pip...
python -m pip install --upgrade pip
if %errorlevel% neq 0 (
    echo WARNING: Failed to upgrade pip. This might be due to a file lock.
    echo Trying alternative pip installation/repair.
    REM Attempt to re-bootstrap pip if the upgrade failed due to a lock
    python -m ensurepip --upgrade
    if %errorlevel% neq 0 (
        echo ERROR: Failed to ensure/repair pip. Please manually check permissions or restart your machine.
        goto :end
    )
)
echo Pip upgraded/ensured.

REM --- Step 4: Install dependencies from requirements.txt ---
echo Installing dependencies from requirements.txt...
pip install -r requirements.txt
pip install -r requirements-dev.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies. Check requirements.txt and your internet connection.
    goto :end
)
echo Dependencies installed.

echo.
echo Setup complete. You can now run your script!
echo.
pause

:end
endlocal