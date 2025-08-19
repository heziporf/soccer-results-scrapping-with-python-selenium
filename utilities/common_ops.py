import json
import time
import pandas as pd
import os
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import test_cases.conftest as conf


def get_json_data(*keys):
    # Get the project root directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    config_path = os.path.join(project_root, 'configuration', 'data.json')

    with open(config_path, 'r') as file:
        data = json.load(file)

    result = data
    for key in keys:
        result = result[key]
    return result


def wait(for_element, elem):
    wait_time = get_json_data('environment', 'wait_time')
    if for_element == 'element_displayed':
        WebDriverWait(conf.driver, wait_time).until(EC.visibility_of_element_located((elem[0], elem[1])))


class For:
    ELEMENT_DISPLAYED = 'element_displayed'


def get_timestamp():
    return str(int(time.time()))


def get_time_stamp():  # Added this for conftest compatibility
    return int(time.time())


def export_to_csv(data, filename):
    export_path = get_json_data('environment', 'export_path')
    # Create full path for export
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    full_export_path = os.path.join(project_root, export_path.lstrip('./'))

    # Create directory if it doesn't exist
    os.makedirs(full_export_path, exist_ok=True)

    # Fix filename - replace problematic characters
    safe_filename = filename.replace("/", "_").replace("\\", "_").replace(":", "_")

    df = pd.DataFrame(data)
    full_path = os.path.join(full_export_path, f"{safe_filename}_{get_timestamp()}.csv")
    df.to_csv(full_path, index=False)
    print(f"✓ Data exported to: {full_path}")
    return full_path