from selenium import webdriver
from helpers import sign_in, calculate, result, make_driver


def test_calculator():
    driver = make_driver()
    driver.maximize_window()

    try:
        # Register and login
        sign_in(driver)

        # Test 1: Addition
        calculate(driver, "10", "5", "Add")
        assert result(driver) == 15
        print("PASS: Addition")

        # Test 2: Multiplication
        calculate(driver, "10", "5", "Multiply")
        assert result(driver) == 50
        print("PASS: Multiplication")


        # Test 3: Negative numbers
        calculate(driver, "-10", "5", "Add")
        assert result(driver) == -5
        print("PASS: Negative numbers")

        # Test 4: Decimal numbers
        calculate(driver, "2.5", "1.5", "Add")
        assert result(driver) == 4
        print("PASS: Decimal numbers")

        # Test 5: Zero
        calculate(driver, "10", "0", "Multiply")
        assert result(driver) == 0
        print("PASS: Zero multiplication")

        # Test 6: Large numbers
        calculate(driver, "1000000", "500000", "Add")
        assert result(driver) == 1500000
        print("PASS: Large numbers")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_calculator()