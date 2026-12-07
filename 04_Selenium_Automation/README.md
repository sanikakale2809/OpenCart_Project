# OpenCart Selenium Automation Framework

## 1. Project Overview

This project focuses on automating the testing of the OpenCart e-commerce application using Python, Selenium WebDriver and Pytest.

The framework follows the Page Object Model (POM) design pattern to improve code reusability, maintainability and test organization.

## 2. Technologies Used

- Python 3.14.2
- Selenium WebDriver 4.54.0
- Pytest 9.2.0
- Pytest HTML Reports
- Allure Pytest
- OpenPyXL
- Page Object Model (POM)
- Git and GitHub

## 3. Project Structure

```text
04_Selenium_Automation/
│
├── Configuration/
├── pageClasses/
├── testClasses/
│   ├── conftest.py
│   └── test_Register.py
├── TestData/
├── Utility/
├── Reports/
├── Screenshots/
├── Logs/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 4. Automation Scope

Currently, the automation project focuses on the OpenCart Registration module.

Test scenarios include:

- Verify Register Account page
- Verify mandatory field validation
- Verify privacy policy validation
- Verify registration using existing email
- Verify successful customer registration

Additional modules will be automated progressively.

## 5. Framework Design

The framework uses:

- Page Object Model for page-level locators and actions
- Pytest for test execution
- Reusable fixtures for browser setup and teardown
- Utility methods for common operations
- HTML reports for execution results
- Screenshots and logs for debugging

## 6. Installation

Clone the repository:

```bash
git clone https://github.com/sanikakale2809/OpenCart_Project.git
```

Navigate to the automation folder:

```bash
cd OpenCart_Project/04_Selenium_Automation
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 7. Test Execution

Run all tests:

```bash
python -m pytest -v -s
```

Run registration tests:

```bash
python -m pytest -v -s testClasses/test_Register.py
```

## 8. Test Reports

HTML reports are generated to review test execution results.

Screenshots and logs are maintained for debugging and failure analysis.

## 9. Application Under Test

OpenCart E-commerce Application

Local application URL:

`http://localhost/opencart/upload/`

## 10. Author

Sanika Kale

GitHub: https://github.com/sanikakale2809