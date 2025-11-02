from selenium import webdriver
from selenium.webdriver.common.by import By

def test_google_title():
    driver = webdriver.Firefox()   # or Chrome if installed
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    driver.quit()
