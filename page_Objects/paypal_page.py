from page_Objects.data_page import Data

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class PayPal:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    input_email_address = (By.XPATH, "//input[@id='email']")

    def INPUT_EMAIL_ADDRESS(self):
        i = Data (self.driver)
        a = wait_for_element(self.driver, *self.input_email_address)
        return a.send_keys(i.paypal_email_address)

    #-------------------------------------------------------------------------------------------------------------------

    click_next = (By.XPATH, "//button[@id='btnNext']")

    def CLICK_NEXT(self):
        a = wait_for_element(self.driver, *self.click_next)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    input_password = (By.XPATH, "//input[@id='password']")

    def INPUT_PASSWORD(self):
        i = Data(self.driver)
        a = wait_for_element(self.driver, *self.input_password)
        return a.send_keys(i.paypal_password)

    #-------------------------------------------------------------------------------------------------------------------

    click_log_in = (By.XPATH, "//button[@id='btnLogin']")

    def CLICK_LOG_IN(self):
        a = wait_for_element(self.driver, *self.click_log_in)
        a.click()
        sleep(10)

    #-------------------------------------------------------------------------------------------------------------------

    click_complete_purchase = (By.XPATH, "//button[text()='Complete Purchase']")

    def CLICK_COMPLETE_PURCHASE(self):
        a = wait_for_element(self.driver, *self.click_complete_purchase)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------