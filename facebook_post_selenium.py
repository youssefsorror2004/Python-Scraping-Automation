import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

POST_TEXT = "Hello from Python & Selenium! Automated test post for Session 10."


def post_to_facebook(post_text):
    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 30)

    try:
        driver.get("https://www.facebook.com/")
        input("Log in to Facebook and wait until your Home Feed loads, then press Enter here...")

        composer_xpath = (
            "//div[@aria-label='Create a post']//div[@role='button'][1]"
            " | //div[@role='button'][.//span[contains(text(), 'on your mind')]]"
            " | //div[@role='button'][.//span[contains(text(), 'بم تفكر') or contains(text(), 'يدور في ذهنك')]]"
        )
        composer_trigger = wait.until(EC.element_to_be_clickable((By.XPATH, composer_xpath)))
        driver.execute_script("arguments[0].click();", composer_trigger)

        text_box = wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//div[@role='dialog']//div[@contenteditable='true' and @role='textbox']"
            ))
        )
        text_box.click()
        text_box.send_keys(post_text)
        time.sleep(2)

        post_btn_xpath = (
            "//div[@role='dialog']//div[@role='button' and "
            "(@aria-label='Post' or @aria-label='نشر' or .//span[text()='Post'] or .//span[text()='نشر'])]"
        )
        post_button = wait.until(EC.element_to_be_clickable((By.XPATH, post_btn_xpath)))
        driver.execute_script("arguments[0].click();", post_button)

        print("Post published successfully!")
        time.sleep(6)

    finally:
        driver.quit()


if __name__ == "__main__":
    post_to_facebook(POST_TEXT)