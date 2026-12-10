from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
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
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-notifications")

    driver = None
    try:
        # Automatically download & use the correct chromedriver for your Chrome version
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

        driver.set_page_load_timeout(15)
        driver.get(url)
        time.sleep(2)                     # give page a moment to settle
        driver.save_screenshot(filename)
        return filename
    except Exception as e:
        print(f"[!] Screenshot failed for {url}: {e}")
        raise
    finally:
        if driver:
            driver.quit()