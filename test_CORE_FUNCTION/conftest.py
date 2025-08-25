import pytest
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver import Firefox
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver import Chrome
from time import sleep

import tempfile
import shutil

# Register custom marker to avoid warnings
def pytest_configure(config):
    config.addinivalue_line("markers", "google_pay: mark test to run with Google Pay (Chrome)")

#-----------------------------------------------------------------------------------------------------------------------
# Browser invocation

@pytest.fixture(scope="function")
def setup(request):
    # Check if the test class or function is marked with 'google_pay'
    use_google_pay = False
    if hasattr(request.node, 'iter_markers'):
        use_google_pay = any(m.name == 'google_pay' for m in request.node.iter_markers())
    else:
        # Fallback for older pytest
        use_google_pay = 'google_pay' in request.keywords

    # if use_google_pay:
    #     # Use Chrome for Google Pay
    #     profile_path = "C:\\Users\\jgabriel\\AppData\\Local\\Google\\Chrome\\User Data\\Profile 2"
    #     chrome_options = ChromeOptions()
    #     chrome_options.headless = False
    #     chrome_options.add_argument(f"--user-data-dir={profile_path}")
    #     chrome_service = ChromeService("C:\\Users\\jgabriel\\Downloads\\SETUP\\chromedriver.exe")
    #     driver = Chrome(service=chrome_service, options=
    if use_google_pay:
        # Create a fresh temporary user-data-dir
        temp_profile = tempfile.mkdtemp()

        chrome_options = ChromeOptions()
        chrome_options.headless = False
        chrome_options.add_argument(f"--user-data-dir={temp_profile}")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option("useAutomationExtension", False)

        chrome_service = ChromeService("C:\\Users\\mbeluang\\Drivers\\chromedriver.exe")
        driver = Chrome(service=chrome_service, options=chrome_options)
    else:
        # Use Firefox for other tests
        profile_path = "C:\\Users\\mbeluang\\AppData\\Roaming\\Mozilla\\Firefox\\Profiles\\f2fxoiuo.default-release"
        firefox_options = FirefoxOptions()
        firefox_options.headless = False
        firefox_options.set_preference("profile", profile_path)
        firefox_service = FirefoxService("C:\\Users\\mbeluang\\Drivers\\geckodriver.exe")
        driver = Firefox(service=firefox_service, options=firefox_options)

    # QA ENVIRONMENT
    driver.get("https://qa-shopfront.cambridgedev.org/")

    # STAGING ENVIRONMENT
    # driver.get("https://release-shopfront.cambridgedev.org/")

    sleep(15)
    driver.maximize_window()
    request.cls.driver = driver  # Attach driver to the test class
    yield
    driver.quit()
