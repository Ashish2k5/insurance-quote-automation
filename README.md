# Insurance Quote Automation

A Selenium-based automation script that fills out a car insurance quote form on an insurance comparison website and scrapes the resulting premium quote into a CSV.

## What it does

1. Opens the insurance site and navigates the "check quote" flow for a car
2. Fills in vehicle details step by step (manufacturer, model, fuel type, variant)
3. Enters registration details (RTO, registration date, policy expiry, NCB claim history)
4. Submits a mobile number to proceed and retrieves the generated quote
5. Scrapes the resulting quote page (premium, GST, total premium, NCB discount, policy dates, etc.)
6. Saves everything to `sample_output.csv`

## Tech stack

- Python
- Selenium WebDriver
- `webdriver-manager` (auto-installs the correct ChromeDriver — no manual driver download needed)

## How to run

```bash
pip install selenium webdriver-manager
python insurance_quote_scraper.py
```

The script uses explicit `WebDriverWait` conditions throughout to wait for each element before interacting with it, rather than relying on fixed `time.sleep()` calls, which makes it more resilient to page load timing.

## Notes

- All input values used (vehicle details, dummy mobile number, registration numbers) are placeholder test data, not real personal information.
- Field-to-XPath mappings are defined in a single `mappings` dictionary, making it easy to add or adjust which fields get scraped from the results page.
- This was built as a personal automation/web-scraping practice project.
