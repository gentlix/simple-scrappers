# simple-scrappers

A collection of small example scrapers that demonstrate using Playwright, Requests, and Selenium to fetch and parse web pages.

## Contents
- Playwright-based examples (headless/browser automation)
- Requests-based examples (simple HTTP requests + parsing)
- Selenium-based examples (browser automation with WebDriver)

## Prerequisites
- Git (to clone)
- Node.js (if using JavaScript/TypeScript Playwright examples) or Python 3.8+ (if examples are Python)
- For Playwright (Node): install browsers via `npx playwright install`
- For Selenium: appropriate WebDriver (ChromeDriver, geckodriver) installed or use a manager like `webdriver-manager`

## Install

Node (example)
PowerShell / CMD:
npm install
npx playwright install

Python (example)
PowerShell / CMD:
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

## Usage

Playwright (Node)
- Run a Playwright script:
  node path/to/playwright-script.js
- Or if TypeScript, build or run via ts-node.

Requests (Python)
- Run a simple requests scraper:
  python path/to/requests_scraper.py

Selenium (Python/Node)
- Ensure the matching WebDriver is on PATH or configured
- Run the Selenium script:
  python path/to/selenium_scraper.py
  OR
  node path/to/selenium_script.js

## Notes
- Sensitive data (API keys, credentials) should go in `.env` — this repo already ignores `.env` files.
- Adjust scripts/paths to match files in this repository.

## Contributing
Contributions welcome. Create issues or PRs with improvements or additional examples.

## License
Specify a license for the project (e.g., MIT).