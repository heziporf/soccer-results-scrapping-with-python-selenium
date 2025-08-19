import pytest
import allure
from workflows.adamchoi_flows import AdamChoiFlows


@pytest.mark.usefixtures('init_web_driver')
class TestAdamChoiExtraction:

    @allure.title("Test: Extract Football Data - Specific Team")
    @allure.description("Extract data for specific team")
    def test_extract_team_data(self):
        """Test extraction for specific team"""
        data = AdamChoiFlows.extract_team_specific_data("England", "Premier League", "2024/2025", "Crystal Palace")
        AdamChoiFlows.verify_extraction_success(data, min_expected_matches=1)
        print("✓ Team-specific extraction test completed successfully!")