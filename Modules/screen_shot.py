from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import os
import time


def snap_shot(url, filename, driver_path=None):
    parent_dir = os.path.dirname(filename)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--window-size=1366,768")

    driver = None
    try:
        if driver_path:
            driver = webdriver.Chrome(service=Service(driver_path), options=options)
        else:
            driver = webdriver.Chrome(options=options)

        driver.set_page_load_timeout(10)
        driver.get(url)
        time.sleep(2)
        driver.save_screenshot(filename)
        return filename
    finally:
        if driver:
            driver.quit()