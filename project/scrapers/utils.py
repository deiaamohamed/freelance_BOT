from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager # User didn't ask for this, but it's good practice. I'll stick to basic setup or assume driver is in path.

def get_selenium_driver():
    """
    Returns a configured Selenium WebDriver (Chrome).
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    # Check if we can find a driver, otherwise might need user intervention or just try default
    try:
        driver = webdriver.Chrome(options=chrome_options) # Assumes chromedriver is in PATH
        return driver
    except Exception as e:
        print(f"Error initializing Selenium driver: {e}")
        return None
