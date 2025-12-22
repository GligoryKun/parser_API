# Wildberries Hybrid API Parser

##  Description
A hybrid Wildberries parser using **Selenium + internal API**.

This project demonstrates a practical approach to scraping protected websites:
- obtaining valid cookies via a real browser
- switching to direct API requests for fast and stable data collection

---

(Data in Russian language)

## Tech Stack
- Python 3.10+
- Selenium
- Requests
- WebDriver Manager
- Logging
- JSON

---

## Features
- Cookie acquisition via Selenium
- Requests-based API parsing
- Pagination support
- Error handling
- Logging system
- Modular project architecture

---

##  Collected Data
- Product name
- Price
- Brand
- Product link

![SCREENSHOT](api_json.png)


---

## Project Structure
```text
wb-hybrid-api-parser/
│
├── main.py          # Entry point
├── browser.py       # Cookie acquisition (Selenium)
├── api.py           # Wildberries API parsing logic
│
├── data_files/      # Parsed results (ignored by git)
├── logs/            # Application logs (ignored by git)
│
├── requirements.txt
├── README.md
└── .gitignore


