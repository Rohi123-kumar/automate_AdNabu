from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


class AdNabuTest:

    def setup(self):
        print("Launching browser in headed mode...")

        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )

        self.wait = WebDriverWait(self.driver, 15)

    def open_store(self):
        print("Opening website...")
        self.driver.get("https://adnabu-store-assignment1.myshopify.com/password")

        # Handle password page if it appears
        try:
            password = self.wait.until(
                EC.presence_of_element_located((By.ID, "password"))
            )
            password.send_keys("AdNabuQA")
            password.send_keys(Keys.ENTER)
            print("Password entered")
        except:
            print("Password page not shown")

    def search_product(self):
        print("Opening search...")

        # Click search icon first
        search_icon = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//summary[contains(@aria-label,'Search')]"))
        )
        search_icon.click()

        print("Entering product name...")

        # Enter search text
        search_box = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@type='search']"))
        )
        search_box.send_keys("The Collection Snowboard: Liquid")
        search_box.send_keys(Keys.ENTER)

    def select_product(self):
        print("Selecting product...")
        product = self.wait.until(
            EC.element_to_be_clickable((By.ID, "CardLink--7801364742234"))
        )
        product.click()

    def add_to_cart(self):
        print("Adding product to cart...")
        add_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@id='ProductSubmitButton-template--19850788667482__main']"))
        )
        add_btn.click()

    def go_to_cart_and_verify(self):
        print("Verifying product in cart...")
        product = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//a[text()='The Collection Snowboard: Liquid']"))
        )

        if product:
            print("Test Passed: Product successfully added to cart")
        else:
            print("Test Failed")

    def teardown(self):
        print("Closing browser...")
        self.driver.quit()


# Run Test
if __name__ == "__main__":
    test = AdNabuTest()

    test.setup()
    test.open_store()
    test.search_product()
    test.select_product()
    test.add_to_cart()
    test.go_to_cart_and_verify()
    test.teardown()    