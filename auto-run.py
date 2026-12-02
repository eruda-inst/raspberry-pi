from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
import pyautogui as auto
import time
import os
from dotenv import load_dotenv

load_dotenv()

username = os.getenv(username)
password = os.getenv(password)

tabs = 19

options = webdriver.ChromeOptions()
options.add_argument('--disable-infobars')
options.add_argument('--start-maximized')
options.add_argument('--private')
options.add_argument('--force-dark-mode')  # Adiciona o modo escuro
options.add_argument('--enable-features=WebUIDarkMode')  # Ativa o modo escuro na interface
options.add_experimental_option("useAutomationExtension", False)
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})

# options.add_argument('--headless')
browser_driver = Service('/usr/lib/chromium-browser/chromedriver')
driver = webdriver.Chrome(options=options, service=browser_driver)
driver.get('http://187.103.0.237:3000')
time.sleep(5)
auto.press('f11')

def press(btn):
    auto.hotkey(btn)

username_input = driver.find_element(By.NAME, 'user')
password_input = driver.find_element(By.NAME, 'password')
form = driver.find_element(By.TAG_NAME, 'form')
username_input.send_keys(username)
password_input.send_keys(password)
form.submit()
time.sleep(2)
driver.get('http://187.103.0.237:3000/playlists')

time.sleep(10)

for i in range(tabs):
    time.sleep(1)
    press('tab')
time.sleep(1)
press('space')
for i in range(2):
    time.sleep(1)
    for i in range(2):
        time.sleep(1)
        press('tab')
    time.sleep(1)
    press('space')
for i in range(2):
    time.sleep(1)
    press('tab')
    time.sleep(1)
    press('space')   

while True:
    time.sleep(1000)

