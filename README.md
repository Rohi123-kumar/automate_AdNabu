## Step 1: Install Python

---
Download and install Python from the official website: "https://www.python.org/downloads/"

Important: During installation, check this box: “Add Python to PATH”

Verify Installation: Open Command Prompt and run:

python --version

---

## Step 2: Install VS Code

---
Download from: "https://code.visualstudio.com/"

Recommended Extensions: Python (by Microsoft)
---

## Step 3: Open Project Folder in VS Code

---
Open your project folder: ADNABU

In VS Code: Click File → Open Folder → Select ADNABU
---

## Step 4: Create Virtual Environment

---
Run: python -m venv venv
---

## Step 5: Activate Virtual Environment
---
Run: venv\Scripts\activate

You should see: (venv)
---

## Step 6: Install Dependencies
---
pip install -r requirements.txt

*** NOTES:-  IF SELENIUM WEBDRIVER NOT INSTALL THEN RUN BELOW COMMAND ***

pip install selenium webdriver-manager
---

## Step 7: Verify Chrome Installed
---
Make sure Google Chrome is installed
(Required for Selenium)
---

## Step 8: Run the Automation Script
---
python tests/test_script.py
---

## What Happens When You Run
---
1. Launch Chrome browser
2. Open AdNabu Test Store
3. Enter password
4. Search product: The Collection Snowboard: Liquid
5. Open product page
6. Add product to cart
7. Verify product in cart
---

## Test Result
---
Test Passed: Product successfully added to cart
---
