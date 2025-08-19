from selenium.webdriver.common.by import By

# AdamChoi Page Elements
country_dropdown = (By.ID, "country")
league_dropdown = (By.ID, "league")
season_dropdown = (By.ID, "season")
all_matches_button = (By.XPATH, "//label[contains(text(), 'All matches')]")


class AdamChoiPage:
    def __init__(self, driver):
        self.driver = driver

    def get_country_dropdown(self):
        return self.driver.find_element(country_dropdown[0], country_dropdown[1])

    def get_league_dropdown(self):
        return self.driver.find_element(league_dropdown[0], league_dropdown[1])

    def get_season_dropdown(self):
        return self.driver.find_element(season_dropdown[0], season_dropdown[1])

    def get_all_matches_button(self):
        return self.driver.find_element(all_matches_button[0], all_matches_button[1])