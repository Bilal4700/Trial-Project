
from time import sleep
from uuid import uuid4
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException

import platform
from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException

URL = "http://localhost:5237"
PASSWORD = "Password123!"


def new_user():
    return "test_" + uuid4().hex[:10]

def make_driver():
    options = webdriver.ChromeOptions()

    if os.environ.get("HEADLESS") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)

    if os.environ.get("HEADLESS") == "1":
        driver.set_window_size(1920, 1080)
    else:
        driver.maximize_window()

    print("Browser window:", driver.get_window_size())

    return driver

def click(driver, text):

    # Blazor continiously renders new button after some time, this retries when balzor replaces a button
    for attempt in range(5): # number of retries
        try:
            driver.find_element(
                By.XPATH,
                f"//button[normalize-space()='{text}']"
            ).click()
            return
        except StaleElementReferenceException:
            sleep(1)

    raise AssertionError("Could not click: " + text)

def fill(driver, field_id, text):
    #  Works for both mac and windows this way
    select_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

    for attempt in range(5):
        try:
            field = driver.find_element(By.ID, field_id)
            field.click()

            # Select all existing text and Delete it
            field.send_keys(select_key, "a")
            field.send_keys(Keys.BACKSPACE)

            # Enter new text
            if text:
                field.send_keys(text)

            sleep(1)
            return

        except StaleElementReferenceException:
            sleep(1)

    raise AssertionError("Could not fill: " + field_id)


def register(driver, username, password=PASSWORD):
    driver.get(URL + "/login")
    sleep(3)

    click(driver, "Need an account?")
    sleep(1)

    fill(driver, "username", username)
    fill(driver, "password", password)

    click(driver, "Create account")
    sleep(2)


def login(driver, username, password=PASSWORD):
    fill(driver, "username", username)
    fill(driver, "password", password)

    click(driver, "Sign in")
    sleep(2)


def sign_in(driver):
    # Creates a separate account for each calculator test
    username = new_user()

    register(driver, username)

    print("Account created")

    login(driver, username)

    assert "/calculator" in driver.current_url

    return username


def calculate(driver, first, second, operation):
    fill(driver, "first-number", first)
    fill(driver, "second-number", second)

    click(driver, operation)
    sleep(2)


def result(driver):
    value = driver.find_element(
        By.CSS_SELECTOR,
        ".result-strip strong"
    ).text

    return float(value.replace(",", ""))
