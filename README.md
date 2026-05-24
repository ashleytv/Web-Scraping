# Web Scraping

A lightweight automation script developed in Python to interface with Shopify's public API endpoints. This tool dynamic yields product catalog data in JSON format, extracts core e-commerce attributes, and structures the output into an Excel spreadsheet (.xlsx) using the Pandas library for inventory control and business logistics.

## Key Features
- **Automated Data Extraction:** Handles HTTP GET requests to retrieve live product data arrays from targeted e-commerce collections.
- **Data Parsing & Cleaning:** Sanitizes and maps key properties such as Titles, SKUs, computed product URLs, image sources, and floating-point pricing.
- **Operational Integration:** Exports structured data directly to Excel, enabling immediate merging with master operational spreadsheets.

## Architecture & Tech Stack
- **Language:** Python 3.x
- **Data Ingestion:** Requests library for HTTP communication.
- **Data Transformation & Export:** Pandas library for DataFrame manipulation and Excel persistence.

---

## Prerequisites & Installation

### Mandatory Dependencies
To run this script locally, ensure you have Python installed along with the required libraries. You can install the dependencies via pip:

```bash
pip install requests pandas openpyxl
