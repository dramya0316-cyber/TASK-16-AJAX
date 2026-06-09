import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.population_page import PopulationPage


def test_world_population_counter(driver):

    driver.get(
        "https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live"
    )

    # Wait for page load
    time.sleep(5)

    # Handle cookie popup if present
    try:
        cookie_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(text(),'Got it')]")
            )
        )
        cookie_button.click()
    except:
        print("Cookie popup not displayed")

    population_page = PopulationPage(driver)

    print("\nWorld Population Counter Started\n")

    try:

        while True:

            count = population_page.get_population_count()

            print(f"Current Population : {count}")

            time.sleep(1)

    except KeyboardInterrupt:

        print("\nProgram stopped by user (CTRL+C)")