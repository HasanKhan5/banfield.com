Banfield Hospital Locations – Enterprise Web Data Extraction Pipeline

📌 Project Summary
• This project implements a production-style web data extraction pipeline built using Python to collect structured hospital location data from the Banfield Pet Hospital website.

• The automation system navigates a hierarchical website structure, extracts business information, parses structured metadata (JSON-LD), and generates a clean analytics-ready dataset exported to Excel.

• The solution demonstrates real-world web automation engineering practices, including session management, resilient parsing strategies, structured data mining, and scalable scraping architecture.


🏗️ System Architecture
Directory Page (Hospitals by State)
            │
            ▼
   Extract Hospital URLs
            │
            ▼
 Visit Detail Pages (Iterative Requests)
            │
            ├── HTML Data Extraction
            └── JSON-LD Metadata Parsing
            │
            ▼
 Structured Dataset Creation (Pandas)
            │
            ▼
 Excel Export / Data Pipeline Output


💼 Skills Demonstrated (Senior Automation Engineering)
• Web scraping architecture design
• Structured data extraction (Schema.org)
• Multi-page crawler implementation
• Data pipeline development
• Fault-tolerant automation
• Production-ready Python scripting


📊 Extracted Data Fields
Hospital Name
Hospital URL
Address
Phone Number
Latitude


🚀 Execution Guide
Install Dependencies
pip install requests beautifulsoup4 lxml pandas openpyxl
Run Scraper
python scraper.py
