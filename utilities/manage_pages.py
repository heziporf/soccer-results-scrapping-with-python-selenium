import test_cases.conftest as conf
from page_objects.adamchoi_page import AdamChoiPage

# Web page objects
adamchoi_page = None


class ManagePages:
    @staticmethod
    def init_adamchoi_page():
        """
        Initialize AdamChoi page object
        """
        globals()['adamchoi_page'] = AdamChoiPage(conf.driver)
        print("✓ AdamChoi page object initialized")