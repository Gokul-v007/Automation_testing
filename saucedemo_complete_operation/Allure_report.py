from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import openpyxl 
import allure
import pytest
import time


def read_logindata(file_path): 
        workbook = openpyxl.load_workbook(file_path)
        login_sheet = workbook.worksheets[0]
        login_data = []

        for row in range(2,login_sheet.max_row+1):
            username = login_sheet.cell(row,2).value
            password = login_sheet.cell(row,3).value
            if username is None or password is None:
                break
            login_data.append((str(username),str(password)))
        workbook.close()
        return login_data
def read_customerdata(file_path):
    workbook = openpyxl.load_workbook(file_path)
    customer_sheet = workbook.worksheets[1]
    customer_data = []

    for row in range(2,customer_sheet.max_row+1):
        first_name = customer_sheet.cell(row, 2).value
        last_name = customer_sheet.cell(row, 3).value
        postal_code = customer_sheet.cell(row, 4).value
        if first_name is None or last_name is None or postal_code is None:
            break
        customer_data.append((str(first_name), str(last_name), str(postal_code)))

    workbook.close()
    return customer_data

class SauceDemo():

    def __init__(self,driver : WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def login_url(self,username,password):

        self.wait.until(EC.visibility_of_element_located((By.ID,"user-name"))).send_keys(username)
        self.wait.until(EC.visibility_of_element_located((By.ID,"password"))).send_keys(password)
        
        time.sleep(2)
        self.driver.find_element(By.ID,"login-button").click()
        time.sleep(2)

        assert "inventory.html" in self.driver.current_url
        print("Login Success")

    def add_cart(self):

        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
        time.sleep(1)
        k = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
        assert k == "1"
        print(f"Count is {k}")
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        time.sleep(2)
        assert "cart.html" in self.driver.current_url
        print("Product Added")
        
    def check_out(self,first_name,last_name,postal_code):
        self.driver.find_element(By.NAME,"checkout").click()
        time.sleep(2)
        self.driver.find_element(By.ID,"first-name").send_keys(first_name)
        time.sleep(1)
        self.driver.find_element(By.ID,"last-name").send_keys(last_name)
        time.sleep(1)
        self.driver.find_element(By.ID,"postal-code").send_keys(postal_code)
        time.sleep(2)
        self.driver.find_element(By.ID,"continue").click()
        time.sleep(2)
        assert "checkout-step-two.html" in self.driver.current_url
        print("Product Checked out")

    def finish(self):
        self.driver.find_element(By.ID,"finish").click()
        time.sleep(2)
        msg = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"complete-header"))).text
        assert msg == "Thank you for your order!"
        print("Order Success")

    def back_home(self):
        self.driver.find_element(By.NAME,"back-to-products").click()
        time.sleep(2)

    def logout(self):
        self.driver.find_element(By.ID,"react-burger-menu-btn").click()
        time.sleep(2)
        self.driver.find_element(By.ID,"logout_sidebar_link").click()
        time.sleep(2)
        

driver = None

# try:
#     login_data = read_logindata("Swaglabs_demo.xlsx")
#     customer_data = read_customerdata("Swaglabs_demo.xlsx")

#     print("Total Login Records:", len(login_data))
#     print("Total Customer Records:", len(customer_data))

#     driver = webdriver.Edge()
#     driver.maximize_window()

#     demo = SauceDemo(driver)

#     i = 0

#     while i < len(login_data) and i < len(customer_data):

#         username, password = login_data[i]
#         first_name, last_name, postal_code = customer_data[i]

#         driver.get("https://www.saucedemo.com/")

#         demo.login_url(username, password)
#         demo.add_cart()
#         demo.check_out(first_name, last_name, postal_code)
#         demo.finish()
#         demo.back_home()
#         demo.logout()

#         i += 1

#     print("All Excel records completed")


# except Exception as e:
#     print(f"An error occurred: {e}")

# finally:
#     if driver:
#         driver.quit()

# Read Excel data
login_data = read_logindata("Swaglabs_demo.xlsx")
customer_data = read_customerdata("Swaglabs_demo.xlsx")


# Browser fixture
@pytest.fixture
def setup():

    driver = webdriver.Edge()
    driver.maximize_window()

    yield driver

    driver.quit()

# Login Test
@pytest.mark.parametrize("username,password", login_data)
@allure.feature("SauceDemo")
@allure.story("Login Test")
def test_login(setup, username, password):

    with allure.step("Open website"):
        setup.get("https://www.saucedemo.com/")
    demo = SauceDemo(setup)
    with allure.step("Login"):
        demo.login_url(username, password)

    assert "inventory.html" in setup.current_url


# Customer Order Test
total_records = min(len(login_data), len(customer_data))


@pytest.mark.parametrize("index", range(total_records))
@allure.feature("SauceDemo")
@allure.story("Customer Order")
def test_customer_order(setup, index):
    username, password = login_data[index]
    first_name, last_name, postal_code = customer_data[index]

    demo = SauceDemo(setup)

    try:
        with allure.step("Open website"):
            setup.get("https://www.saucedemo.com/")

        with allure.step("Login"):
            demo.login_url(username, password)

        with allure.step("Add product to cart"):
            demo.add_cart()

        with allure.step("Checkout"):
            demo.check_out(first_name, last_name, postal_code)

        with allure.step("Finish order"):
            demo.finish()

        with allure.step("Back home"):
            demo.back_home()

        with allure.step("Logout"):
            demo.logout()

    except Exception as e:
        print(f"An error occured :{e}")
