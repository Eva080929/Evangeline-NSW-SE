# NSW Walks Automation Suite

## Overview
This project automates end-to-end functional and UI testing of the **Walks Near Me** map on [nsw.gov.au](https://www.nsw.gov.au).  
The suite uses **Playwright with Pytest** to validate location search, filter functionality, map pin display, and popup details.

---

## Tech Stack
- **Language:** Python 3.13  
- **Framework:** Pytest  
- **Automation Tool:** Playwright  
- **Reports:** pytest-html  

---

## Project Structure
nsw_walks_automation/
│
├── pages/
│ └── walks_near_me_page.py # Page Object Model for map interactions
│
├── steps/
│ └── test_walks_near_me.py # All Playwright test cases
│
├── pytest.ini # Pytest configuration
├── requirements.txt # Project dependencies
└── README.md # Project documentation


---

## Test Cases

| **Test ID** | **Test Name** | **Description** | **Marker** |
|--------------|----------------|-----------------|-------------|
| **TC01** | Verify location search | Ensures user can search for a valid suburb and pins load correctly. | `@pytest.mark.smoke` |
| **TC02** | Verify category pins | Validates each category (Walk, Event, etc.) has at least one visible pin. | `@pytest.mark.regression` |
| **TC03** | Verify Open Space filter | Confirms only “Open Space” pins remain visible when filter is applied. | `@pytest.mark.functional` |
| **TC04** | Verify Tumbalong Park popup | Confirms the popup shows correct name and distance label. | `@pytest.mark.ui` |

---

## How to Run Tests

### Install dependencies
```bash
pip install -r requirements.txt

## Run all test cases(headed mode)
pytest -v --headed --base-url=https://www.nsw.gov.au

## Run individual test cases
pytest -k "test_verify_user_can_perform_a_location_search" -v --headed --base-url=https://www.nsw.gov.au
pytest -k "test_verify_user_can_perform_a_location_search" -v --headed --base-url=https://www.nsw.gov.au
pytest -k "test_verify_each_category_has_at_least_one_pin" -v --headed --base-url=https://www.nsw.gov.au
pytest -k "test_verify_only_open_space_pins_are_visible" -v --headed --base-url=https://www.nsw.gov.au


## Run all tests and generate the report
Run all tests and generate the report

## Generate HTML report
pytest -v --headed --base-url=https://www.nsw.gov.au --html=report.html

## View the generated report
-> After the run completes, you’ll see something like:

---------------------------------- Generated html report: file:///C:/Users/chris/nsw_walks_automation/report.html -----------------------------------

-> To open it:

Copy the full path from terminal

Paste it in your browser’s address bar
Example:file:///C:/Users/chris/nsw_walks_automation/report.html













