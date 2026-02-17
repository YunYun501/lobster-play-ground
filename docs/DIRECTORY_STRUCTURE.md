# Directory Structure Documentation

## Overview
This repository is organized into logical directories for better navigation and maintenance.

## Directory Tree

```
.
├── README.md                    # Main repository documentation
├── starcraft/                   # Game development project
│   ├── README.md               # Game project documentation
│   ├── index.html              # Web interface
│   ├── game.js                 # JavaScript game logic
│   ├── starcraft_pygame.py     # Python PyGame implementation
│   ├── starcraft_rts.py        # RTS game logic
│   ├── test_game.html          # Web game tests
│   ├── test_game.py            # Python game tests
│   ├── package.json            # Node.js dependencies
│   ├── requirements.txt        # Python dependencies
│   └── .gitattributes          # Git configuration
│
├── reinforcement_learning/      # AI research project
│   ├── README.md               # RL project documentation
│   ├── README_RL_Papers.md     # Papers documentation
│   ├── RL_Papers_Summary.md    # Papers summary
│   ├── download_rl_papers.py   # Paper downloader
│   ├── fetch_arxiv.py          # ArXiv fetcher
│   ├── rl_papers_finder.py     # Paper search tool
│   └── rl_papers/              # Downloaded research papers
│       ├── [5 PDF papers]
│
├── sse_data/                   # Financial analysis project
│   ├── fetch_sse.bat           # Windows batch script
│   ├── fetch_sse_data.py       # Main data fetcher
│   ├── fetch_sse_top50.bat     # Top 50 batch script
│   ├── fetch_sse_top50_comprehensive.py  # Comprehensive analysis
│   ├── requirements_sse.txt    # Python dependencies
│   ├── sse_2024_12_report.xlsx # Excel report
│   ├── SSE_REPORT_README.md    # Report documentation
│   ├── SSE_REPORT_SUMMARY.txt  # Report summary
│   ├── SSE_TOP50_REPORT_README.md  # Top 50 documentation
│   └── FINAL_SUMMARY_SSE_REPORTS.txt  # Final summary
│
├── ai_reports/                 # AI analysis project
│   ├── AI_Coding_Agents_Comparison_Report.md    # Markdown report
│   ├── AI_Coding_Agents_Comparison_Report.pdf   # PDF report
│   ├── Detailed_AI_Coding_Agents_Report.pdf     # Detailed PDF
│   └── PDF_CONVERSION_INSTRUCTIONS.md           # Conversion guide
│
├── scripts/                    # Utility scripts
│   ├── convert_to_pdf.bat      # Windows PDF conversion
│   └── convert_to_pdf.py       # Python PDF conversion
│
└── docs/                       # Documentation
    └── DIRECTORY_STRUCTURE.md  # This file
```

## File Types by Directory

### starcraft/
- **Web files**: HTML, JavaScript
- **Python files**: Game implementations, tests
- **Configuration**: package.json, requirements.txt

### reinforcement_learning/
- **Python scripts**: Data fetching, paper management
- **PDF documents**: Research papers
- **Markdown files**: Documentation

### sse_data/
- **Python scripts**: Financial data analysis
- **Batch files**: Windows automation
- **Excel files**: Data reports
- **Text files**: Summaries and documentation

### ai_reports/
- **Markdown files**: Report source
- **PDF files**: Generated reports
- **Documentation**: Conversion instructions

### scripts/
- **Python scripts**: General utilities
- **Batch files**: Windows automation

## Navigation Tips

1. **Start with README.md** for overall project overview
2. **Check individual directory READMEs** for project-specific details
3. **Python scripts** are the main executables in each project
4. **Batch files** (.bat) are for Windows automation
5. **Documentation files** (.md) explain each component

## Adding New Projects

When adding new projects:
1. Create a new directory with descriptive name
2. Add a README.md in the directory
3. Keep related files together
4. Update this documentation if needed
5. Consider adding to main README.md

## Maintenance

- Keep directory names lowercase with underscores for spaces
- Use descriptive file names
- Group related files together
- Update documentation when structure changes
- Remove unused or temporary files