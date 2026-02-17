@echo off
echo [INFO] Cleaning up repository structure...
echo.

echo [INFO] Checking for temporary files...
if exist "~$sse_top50_dec_2024_comprehensive.xlsx" (
    echo [INFO] Found temporary Excel file: ~$sse_top50_dec_2024_comprehensive.xlsx
    echo [INFO] This is a locked temporary file - please close Excel and try again
)

echo.
echo [INFO] Checking directory structure...
echo.
echo Root directory:
dir /B
echo.
echo sse_data directory:
dir sse_data /B
echo.
echo ai_reports directory:
dir ai_reports /B
echo.
echo scripts directory:
dir scripts /B
echo.
echo docs directory:
dir docs /B
echo.
echo [INFO] Cleanup complete!
echo [INFO] Note: If you see any ~$ files, close Excel and delete them manually.