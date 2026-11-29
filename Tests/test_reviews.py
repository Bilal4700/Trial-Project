from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

from helpers import URL, make_driver


def test_reviews():
    driver = make_driver()
    driver.maximize_window()

    try:
        # Navigate to the homepage
        driver.get(URL)
        sleep(2)

        # Navigate to the reviews page
        driver.find_element(
            By.XPATH,
            "//a[@href='reviews' and @class='raptor-nav-link']"
        ).click()
        sleep(2)

        # Enter reviewer name
        driver.find_element(By.ID, "review-name").send_keys("Review Bot")
        sleep(2)

        # Enter review comment
        driver.find_element(By.ID, "review-comment").send_keys(
            "This is a test review."
        )
        sleep(2)

        # Submit review
        driver.find_element(
            By.CSS_SELECTOR,
            "button.raptor-primary-button[type='submit']"
        ).click()
        sleep(2)

        print("PASS: Review submission completed")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_reviews()