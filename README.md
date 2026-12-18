# Cart Automation Testing

A simple automation testing project for the [SauceDemo](https://www.saucedemo.com/) shopping website using Python, Selenium and Pytest.

## Technologies Used

- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)

## Test Scenarios

- Verify successful login and the Products page
- Sort products by name (Z to A)
- Add a backpack to the cart and verify its details

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/chiragshetty6/cart-automation-testing.git
   cd cart-automation-testing
   ```

2. Install the required packages (Python and Google Chrome must be installed):

   ```bash
   pip install selenium pytest
   ```

3. Run the tests:

   ```bash
   python -m pytest -v
   ```

## Project Structure

```text
cart-automation-testing/
├── conftest.py                 # Chrome WebDriver fixture
├── pages/
│   └── inventory_page.py      # Page Object Model
├── tests/
│   └── test_product_cart.py   # Automated test cases
└── README.md
```

The tests open SauceDemo in Chrome and use its standard demo login. An internet connection is required.
