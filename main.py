from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium import webdriver
import time

SITE_URL = "https://www.aydin.edu.tr/tr-tr/akademik/yuksekokullar/yabancidiller/hazirlik/Pages/Seviye-Belirleme-Ve-Nuafiyet-S%C4%B1nav%C4%B1-Sonu%C3%A7lar%C4%B1-(2025---2026-%C3%96%C4%9Frenciler).aspx"


def main():

    try:
        service = Service('./chromedriver')
        options = Options()
        options.add_argument('--headless')
        driver = webdriver.Chrome(service=service, options=options)
    except Exception as e:
        print(f"Failed to initilize selenium: {e}")

    try:
        driver.get(SITE_URL)
        driver.get_screenshot_as_file("screenshot.png")

        time.sleep(5)
        last_updated_status = driver.find_element(
            By.ID,
            "guncelleme"
        ).text.replace("güncelleme: ", "")

        print(last_updated_status)

        if last_updated_status == "9/2/2025 11:30":
            driver.quit()
            print("RESULTS HAVE UPDATE")
            driver2 = webdriver.Chrome(service=service)
            for i in range(4):
                driver2.get(SITE_URL)
                input()

    except Exception as e:
        print(f"Failed to get url or find content: {e}")


if __name__ == "__main__":
    main()
