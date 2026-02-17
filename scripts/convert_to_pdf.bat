@echo off
echo ========================================
echo AI Coding Agents Report - PDF Conversion
echo ========================================
echo.

REM Check if markdown file exists
if not exist "AI_Coding_Agents_Comparison_Report.md" (
    echo [ERROR] Markdown file not found: AI_Coding_Agents_Comparison_Report.md
    echo Please make sure the file exists in the current directory.
    pause
    exit /b 1
)

echo [INFO] Found markdown report file
echo [INFO] Size: %~z0 bytes
echo.

echo ========================================
echo PDF Conversion Options:
echo ========================================
echo.
echo 1. Open HTML version in browser (recommended for Windows)
echo    - Creates an HTML file
echo    - Opens in default browser
echo    - Use browser's Print > Save as PDF
echo.
echo 2. Manual conversion instructions
echo    - Open the .md file in any markdown viewer
echo    - Use Print function to save as PDF
echo.
echo 3. Use online converter
echo    - Visit: https://www.markdowntopdf.com
echo    - Upload the .md file
echo    - Download PDF
echo.
echo ========================================

set /p choice="Select option (1, 2, or 3): "

if "%choice%"=="1" (
    echo.
    echo [INFO] Creating HTML version...
    
    REM Create a simple HTML file
    (
    echo ^<!DOCTYPE html^>
    echo ^<html lang="en"^>
    echo ^<head^>
    echo     ^<meta charset="UTF-8"^>
    echo     ^<meta name="viewport" content="width=device-width, initial-scale=1.0"^>
    echo     ^<title^>AI Coding Agents Comparison Report^</title^>
    echo     ^<style^>
    echo         body {
    echo             font-family: Arial, sans-serif;
    echo             line-height: 1.6;
    echo             margin: 0;
    echo             padding: 20px;
    echo             max-width: 1200px;
    echo             margin: 0 auto;
    echo         }
    echo         h1, h2, h3 {
    echo             color: #333;
    echo             border-bottom: 2px solid #eee;
    echo             padding-bottom: 10px;
    echo         }
    echo         table {
    echo             border-collapse: collapse;
    echo             width: 100%%;
    echo             margin: 20px 0;
    echo         }
    echo         th, td {
    echo             border: 1px solid #ddd;
    echo             padding: 12px;
    echo             text-align: left;
    echo         }
    echo         th {
    echo             background-color: #f4f4f4;
    echo             font-weight: bold;
    echo         }
    echo         tr:nth-child(even) {
    echo             background-color: #f9f9f9;
    echo         }
    echo         code {
    echo             background-color: #f4f4f4;
    echo             padding: 2px 4px;
    echo             border-radius: 3px;
    echo             font-family: 'Courier New', monospace;
    echo         }
    echo         pre {
    echo             background-color: #f4f4f4;
    echo             padding: 15px;
    echo             border-radius: 5px;
    echo             overflow-x: auto;
    echo         }
    echo         .instructions {
    echo             background-color: #f0f8ff;
    echo             padding: 20px;
    echo             border-radius: 5px;
    echo             margin: 20px 0;
    echo             border-left: 4px solid #007acc;
    echo         }
    echo     ^</style^>
    echo ^</head^>
    echo ^<body^>
    echo     ^<div class="instructions"^>
    echo         ^<h2^>How to Convert to PDF^</h2^>
    echo         ^<ol^>
    echo             ^<li^>Press ^<strong^>Ctrl+P^</strong^> (Windows) or ^<strong^>Cmd+P^</strong^> (Mac)^</li^>
    echo             ^<li^>In the print dialog, select "Save as PDF" as printer^</li^>
    echo             ^<li^>Adjust margins to "Minimum" for best results^</li^>
    echo             ^<li^>Check "Background graphics" option^</li^>
    echo             ^<li^>Click "Save" and choose filename/location^</li^>
    echo         ^</ol^>
    echo         ^<p^>^<strong^>Tip:^</strong^> Chrome and Edge work best for this.^</p^>
    echo     ^</div^>
    echo     ^<hr^>
    ) > "AI_Coding_Agents_Comparison_Report.html"
    
    REM Append markdown content (simplified)
    type "AI_Coding_Agents_Comparison_Report.md" >> "AI_Coding_Agents_Comparison_Report.html"
    
    (
    echo     ^<div class="instructions"^>
    echo         ^<p^>^<strong^>Report generated:^</strong^> February 16, 2026^</p^>
    echo         ^<p^>Use browser's Print function (Ctrl+P) to save as PDF.^</p^>
    echo     ^</div^>
    echo ^</body^>
    echo ^</html^>
    ) >> "AI_Coding_Agents_Comparison_Report.html"
    
    echo [SUCCESS] Created: AI_Coding_Agents_Comparison_Report.html
    echo.
    echo [INFO] Opening in default browser...
    start "" "AI_Coding_Agents_Comparison_Report.html"
    
) else if "%choice%"=="2" (
    echo.
    echo ========================================
    echo Manual Conversion Instructions:
    echo ========================================
    echo.
    echo 1. Open "AI_Coding_Agents_Comparison_Report.md" in:
    echo    - Visual Studio Code (with Markdown Preview)
    echo    - Typora (markdown editor)
    echo    - Any text editor with print capability
    echo.
    echo 2. Use the application's Print function
    echo.
    echo 3. Select "Microsoft Print to PDF" as printer
    echo.
    echo 4. Save the PDF file
    echo.
    pause
    
) else if "%choice%"=="3" (
    echo.
    echo ========================================
    echo Online Conversion:
    echo ========================================
    echo.
    echo Recommended online converters:
    echo.
    echo 1. https://www.markdowntopdf.com
    echo    - Simple drag and drop
    echo    - Free, no registration
    echo.
    echo 2. https://md2pdf.netlify.app
    echo    - Paste markdown content
    echo    - Download PDF
    echo.
    echo 3. https://www.pdfcrowd.com/html-to-pdf-api/
    echo    - More advanced options
    echo    - API available
    echo.
    echo [INFO] Opening first converter in browser...
    start "" "https://www.markdowntopdf.com"
    pause
    
) else (
    echo.
    echo [ERROR] Invalid choice. Please run the script again.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Conversion Complete!
echo ========================================
echo.
echo Files in current directory:
echo.
dir *.md *.html 2>nul
echo.
pause