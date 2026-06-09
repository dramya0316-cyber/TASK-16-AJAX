from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PopulationPage:

    # XPath for world population counter
    population_count_xpath = "//div[contains(@class,'counter-ticker')]"

    def __init__(self, driver):
        self.driver = driver

    def get_population_count(self):
        population = WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located(
                (By.XPATH, self.population_count_xpath)
            )
        )
        return population.text