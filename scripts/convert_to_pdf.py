#!/usr/bin/env python3
"""
Script to convert Markdown report to PDF
Requires: markdown, weasyprint, or alternative PDF generation method
"""

import os
import sys
import subprocess
import tempfile

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import markdown
        print("[INFO] markdown package is available")
        return True
    except ImportError:
        print("[WARNING] markdown package not found")
        return False

def convert_with_browser(md_file, pdf_file):
    """
    Alternative method: Open in browser and print to PDF
    This works on most systems without extra dependencies
    """
    print(f"[INFO] Creating HTML version for manual conversion")
    
    # Create a simple HTML file
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Coding Agents Comparison Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 20px;
            max-width: 1200px;
            margin: 0 auto;
        }}
        h1, h2, h3 {{
            color: #333;
            border-bottom: 2px solid #eee;
            padding-bottom: 10px;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background-color: #f4f4f4;
            font-weight: bold;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px 4px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }}
        pre {{
            background-color: #f4f4f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        .highlight {{
            background-color: #fffacd;
            padding: 2px;
        }}
        .footer {{
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #eee;
            font-size: 0.9em;
            color: #666;
        }}
    </style>
</head>
<body>
    <h1>AI Coding Agents Comparison Report</h1>
    <p><strong>Report Generated:</strong> February 16, 2026<br>
    <strong>Author:</strong> AI Analysis<br>
    <strong>Source:</strong> Public documentation, GitHub repositories, and official websites</p>
    
    <div style="background-color: #f0f8ff; padding: 20px; border-radius: 5px; margin: 20px 0;">
        <h2>Quick Conversion Instructions:</h2>
        <ol>
            <li>Open this HTML file in your browser (Chrome, Firefox, Edge, etc.)</li>
            <li>Press <code>Ctrl+P</code> (Windows/Linux) or <code>Cmd+P</code> (Mac)</li>
            <li>In print dialog, select "Save as PDF" as printer</li>
            <li>Adjust margins and layout if needed</li>
            <li>Click "Save" to create PDF file</li>
        </ol>
        <p><strong>Note:</strong> For best results, use Chrome/Edge and select "Background graphics" in print settings.</p>
    </div>
    
    <hr>
    
    <div id="content">
        <!-- The markdown content will be inserted here -->
        {read_markdown_content(md_file)}
    </div>
    
    <div class="footer">
        <p>This report was generated programmatically. For the most up-to-date information,
        please refer to the official documentation of each tool.</p>
        <p>Conversion method: Browser Print to PDF</p>
    </div>
    
    <script>
        // Add print button for convenience
        document.addEventListener('DOMContentLoaded', function() {{
            var printBtn = document.createElement('button');
            printBtn.innerHTML = '📄 Print to PDF';
            printBtn.style.cssText = 'position: fixed; top: 20px; right: 20px; padding: 10px 15px; background: #007acc; color: white; border: none; border-radius: 5px; cursor: pointer; z-index: 1000;';
            printBtn.onclick = function() {{
                window.print();
            }};
            document.body.appendChild(printBtn);
        }});
    </script>
</body>
</html>"""
    
    # Write HTML file
    html_file = md_file.replace('.md', '.html')
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"[SUCCESS] Created HTML file: {html_file}")
    print(f"[INSTRUCTIONS] Open {html_file} in your browser and use Print > Save as PDF")
    return html_file

def read_markdown_content(md_file):
    """Read and format markdown content for HTML"""
    try:
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Simple markdown to HTML conversion (basic)
        html = content
        
        # Convert headers
        html = html.replace('# ', '<h1>').replace('\n#', '</h1>\n<h1>')
        html = html.replace('## ', '<h2>').replace('\n##', '</h2>\n<h2>')
        html = html.replace('### ', '<h3>').replace('\n###', '</h3>\n<h3>')
        
        # Convert code blocks
        html = html.replace('```', '<pre><code>').replace('```', '</code></pre>')
        
        # Convert tables (simple)
        lines = html.split('\n')
        in_table = False
        table_html = []
        result_lines = []
        
        for line in lines:
            if '|' in line and '---' not in line:
                if not in_table:
                    in_table = True
                    table_html = ['<table>']
                
                cells = [cell.strip() for cell in line.split('|') if cell.strip()]
                if cells:
                    table_html.append('<tr>')
                    for cell in cells:
                        table_html.append(f'<td>{cell}</td>')
                    table_html.append('</tr>')
            else:
                if in_table:
                    in_table = False
                    table_html.append('</table>')
                    result_lines.append('\n'.join(table_html))
                result_lines.append(line)
        
        if in_table:
            table_html.append('</table>')
            result_lines.append('\n'.join(table_html))
        
        return '<br>\n'.join(result_lines)
    
    except Exception as e:
        return f"<p>Error reading markdown content: {str(e)}</p>"

def main():
    """Main conversion function"""
    md_file = "AI_Coding_Agents_Comparison_Report.md"
    
    if not os.path.exists(md_file):
        print(f"[ERROR] Markdown file not found: {md_file}")
        print("[INFO] Creating a sample markdown file...")
        create_sample_markdown()
    
    print(f"[INFO] Converting {md_file} to PDF...")
    
    # Method 1: Try using weasyprint if available
    try:
        import weasyprint
        print("[INFO] Using weasyprint for PDF generation")
        
        # Convert markdown to HTML first
        import markdown
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
        
        # Create full HTML document
        full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>AI Coding Agents Comparison Report</title>
    <style>
        @page {{
            size: A4;
            margin: 2cm;
        }}
        body {{
            font-family: Arial, sans-serif;
            line-height: 1.6;
        }}
        h1, h2, h3 {{
            color: #333;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        th {{
            background-color: #f2f2f2;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px 4px;
        }}
    </style>
</head>
<body>
    <h1>AI Coding Agents Comparison Report</h1>
    {html_content}
</body>
</html>"""
        
        # Generate PDF
        pdf_file = md_file.replace('.md', '.pdf')
        weasyprint.HTML(string=full_html).write_pdf(pdf_file)
        print(f"[SUCCESS] PDF created: {pdf_file}")
        
    except ImportError:
        print("[INFO] weasyprint not available, using browser method")
        pdf_file = md_file.replace('.md', '.pdf')
        html_file = convert_with_browser(md_file, pdf_file)
        print(f"[INFO] Open {html_file} in browser and print to PDF")
    
    except Exception as e:
        print(f"[ERROR] PDF generation failed: {e}")
        print("[INFO] Falling back to browser method")
        pdf_file = md_file.replace('.md', '.pdf')
        html_file = convert_with_browser(md_file, pdf_file)
        print(f"[INFO] Open {html_file} in browser and print to PDF")

def create_sample_markdown():
    """Create a sample markdown file if none exists"""
    sample_content = """# Sample Report

## This is a sample

This would be your comparison report content.

| Tool | Type | Cost |
|------|------|------|
| OpenCode | Open Source | Free |
| Claude Code | Commercial | $20/month |
| Codex | API (Deprecated) | Pay-per-use |

"""
    
    with open("AI_Coding_Agents_Comparison_Report.md", 'w', encoding='utf-8') as f:
        f.write(sample_content)
    print("[INFO] Created sample markdown file")

if __name__ == "__main__":
    main()