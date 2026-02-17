@echo off
echo ========================================
echo Shanghai Stock Exchange Data Fetcher
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [INFO] Python detected
echo.

REM Check if required packages are installed
echo [INFO] Checking for required packages...
python -c "import yfinance, pandas, openpyxl, numpy" >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing required packages...
    pip install -r requirements_sse.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install packages
        echo Please install manually: pip install yfinance pandas openpyxl numpy
        pause
        exit /b 1
    )
    echo [SUCCESS] Packages installed
) else (
    echo [INFO] All required packages are already installed
)

echo.
echo ========================================
echo Running Shanghai Stock Exchange Fetcher
echo ========================================
echo.
echo [INFO] This will fetch SSE data for December 2024
echo [INFO] and generate an Excel report
echo.
echo Press any key to continue...
pause >nul

echo.
echo [INFO] Starting data fetch...
echo.

REM Run the Python script
python fetch_sse_data.py

echo.
echo ========================================
echo Process Complete
echo ========================================
echo.
echo If successful, look for: sse_2024_12_report.xlsx
echo.
dir *.xlsx 2>nul
echo.
pause