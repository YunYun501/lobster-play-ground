@echo off
echo ========================================
echo Shanghai Stock Exchange Top 50 Stocks
echo Comprehensive Report Generator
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
    pip install yfinance pandas openpyxl numpy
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
echo Running Top 50 SSE Stocks Report Generator
echo ========================================
echo.
echo [INFO] This will fetch data for 50+ SSE stocks for December 2024
echo [INFO] and generate a comprehensive Excel report with 10+ sheets
echo.
echo Press any key to continue...
pause >nul

echo.
echo [INFO] Starting data fetch...
echo.

REM Run the Python script
python fetch_sse_top50_comprehensive.py

echo.
echo ========================================
echo Process Complete
echo ========================================
echo.
echo If successful, look for: sse_top50_dec_2024_comprehensive.xlsx
echo.
dir *.xlsx 2>nul
echo.
pause