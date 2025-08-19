import allure
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from extensions.ui_actions import UiActions
from extensions.verifications import Verifications
from utilities.common_ops import export_to_csv
import utilities.manage_pages as pages


class AdamChoiFlows:

    @staticmethod
    @allure.step("Extract football data for {country} {league} {season} - Team: {team_name}")
    def extract_team_specific_data(country: str, league: str, season: str, team_name: str):
        """Extract data for specific team"""
        page = pages.adamchoi_page

        print("⏳ Please wait while data is being extracted...")

        try:
            # Select filters
            print(f"Selecting country: {country}")
            UiActions.select_by_text(page.get_country_dropdown(), country)

            print(f"Selecting league: {league}")
            UiActions.select_by_text(page.get_league_dropdown(), league)
            time.sleep(3)

            print(f"Selecting season: {season}")
            UiActions.select_by_text(page.get_season_dropdown(), season)
            time.sleep(2)

            # Check for premium restriction
            AdamChoiFlows._check_premium_restriction()

            # Click All matches button
            print("Clicking All matches button")
            UiActions.click(page.get_all_matches_button())
            time.sleep(3)

            # Extract team data
            print(f"Extracting data for team: {team_name}")
            return AdamChoiFlows._extract_single_team_data(country, league, season, team_name)

        except NoSuchElementException as e:
            error_msg = f"❌ Wrong input detected! Please check spelling or try different country/league/season/team combination. Error: {str(e)}"
            print(error_msg)
            raise Exception(error_msg)

        except TimeoutException as e:
            error_msg = f"❌ Timeout while loading data! Please check spelling or try different parameters. Error: {str(e)}"
            print(error_msg)
            raise Exception(error_msg)

        except Exception as e:
            error_msg = f"❌ Unexpected error occurred! Please verify your input parameters. Error: {str(e)}"
            print(error_msg)
            raise Exception(error_msg)

    @staticmethod
    def _extract_single_team_data(country: str, league: str, season: str, team_name: str):
        """Extract data for a single team"""
        page = pages.adamchoi_page

        try:
            # Get team matches
            team_matches = AdamChoiFlows._get_team_matches(team_name)
            print(f"Found {len(team_matches)} match elements for {team_name}")

            # Extract match data
            date = []
            home_team = []
            score = []
            away_team = []

            for i, match in enumerate(team_matches):
                try:
                    cells = match.find_elements(By.XPATH, "./td")
                    if len(cells) >= 5:
                        date_text = cells[0].text.strip()
                        home_text = cells[2].text.strip()
                        score_text = cells[3].text.strip()
                        away_text = cells[4].text.strip()

                        date.append(date_text)
                        home_team.append(home_text)
                        score.append(score_text)
                        away_team.append(away_text)

                        print(f"Match {i}: {home_text} vs {away_text} - {score_text}")

                except Exception as e:
                    print(f"Error extracting match {i}: {e}")
                    continue

            # Create data dictionary
            data = {
                'date': date,
                'home_team': home_team,
                'score': score,
                'away_team': away_team
            }

            # Export to CSV
            filename = f"{country}_{league}_{season}_{team_name}".replace(" ", "_")
            export_to_csv(data, filename)

            print(f"✓ Extracted {len(date)} matches for {team_name}")
            return data

        except NoSuchElementException:
            available_teams = AdamChoiFlows._get_available_teams()
            error_msg = f"❌ Team '{team_name}' not found! Available teams: {', '.join(available_teams)}"
            print(error_msg)
            raise Exception(error_msg)

    @staticmethod
    def _get_team_matches(team_name: str):
        """Get matches for specific team - Business logic method"""
        page = pages.adamchoi_page
        all_matches = page.driver.find_elements(By.TAG_NAME, "tr")

        team_matches = []
        for match in all_matches:
            try:
                match_text = match.text
                if team_name in match_text and (' - ' in match_text):
                    team_matches.append(match)
            except:
                continue

        print(f"Found {len(team_matches)} matches containing '{team_name}'")
        return team_matches

    @staticmethod
    def _get_available_teams():
        """Get list of all available team names - Business logic method"""
        page = pages.adamchoi_page
        team_elements = page.driver.find_elements(By.XPATH, "//div[contains(text(), ' Overall O/U')]")
        teams = []
        for elem in team_elements:
            team_text = elem.text
            if 'Overall O/U' in team_text:
                team_name = team_text.split(' Overall O/U')[0].strip()
                if team_name:
                    teams.append(team_name)
        return teams

    @staticmethod
    def _check_premium_restriction():
        """Check if premium restriction message is displayed"""
        try:
            page = pages.adamchoi_page
            premium_message = page.driver.find_element(By.XPATH,
                                                       "//h3[text()='This league is only available to Premium users']")
            if premium_message.is_displayed():
                error_msg = "❌ This data is only supported for Premium users. Please upgrade your account or try a different league."
                print(error_msg)
                raise Exception(error_msg)
        except NoSuchElementException:
            pass

    @staticmethod
    @allure.step("Verify extraction results")
    def verify_extraction_success(data: dict, min_expected_matches: int = 1):
        """Verify that data extraction was successful"""
        required_fields = ['date', 'home_team', 'score', 'away_team']
        for field in required_fields:
            if field not in data:
                raise AssertionError(f"Missing required field: {field}")

        match_count = len(data['date'])
        Verifications.verify_equals(match_count, len(data['home_team']))
        Verifications.verify_equals(match_count, len(data['score']))
        Verifications.verify_equals(match_count, len(data['away_team']))

        if match_count < min_expected_matches:
            raise AssertionError(
                f"Insufficient data extracted! Expected at least {min_expected_matches} matches, but got {match_count}")

        non_empty_scores = [score for score in data['score'] if score.strip()]
        if len(non_empty_scores) == 0:
            raise AssertionError("No valid match scores found in extracted data!")

        print(f"✓ Verification passed: {match_count} matches extracted with valid data structure")
        return True