from time import sleep
from selenium import webdriver

from helpers import (URL, PASSWORD, new_user,register, login, fill, click)
from helpers import make_driver


def test_authentication():
    driver = make_driver()

    try:
        # Test 1: Register and login
        username = new_user()

        register(driver, username)
        login(driver, username)

        assert "/calculator" in driver.current_url
        print("PASS: Registration and login")

        # Test 2: Incorrect password
        driver.get(URL + "/login")
        sleep(2)

        fill(driver, "username", username)
        fill(driver, "password", "WrongPassword123!")

        click(driver, "Sign in")
        sleep(2)

        assert "/calculator" not in driver.current_url
        print("PASS: Incorrect password rejected")

        # Test 3: Invalid username
        driver.get(URL + "/login")
        sleep(2)

        fill(driver, "username", "Wrong_username!")
        fill(driver, "password", PASSWORD)

        click(driver, "Sign in")
        sleep(2)

        assert "/calculator" not in driver.current_url
        print("PASS: Invalid username rejected")

    except Exception:
        driver.save_screenshot("auth_error.png")
        print("Current URL:", driver.current_url)
        print("Browser window:", driver.get_window_size())
        raise

    finally:
        driver.quit()


if __name__ == "__main__":
    test_authentication()