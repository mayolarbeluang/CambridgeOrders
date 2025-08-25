from page_Objects.data_page       import Data
from page_Objects.google_pay_page import Google_Pay

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Payer_Authentication:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    authentication_frame = (By.XPATH, "//iframe[contains(@class,'iframe')]")

    def AUTHENTICATION_FRAME(self):
        a = wait_for_element(self.driver, *self.authentication_frame)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    input_authentication = (By.XPATH, "//input[@class='input-field']")

    def INPUT_AUTHENTICATION(self):
        i = Data (self.driver)
        a = wait_for_element(self.driver, *self.input_authentication)
        return a.send_keys(i.authentication)

    #-------------------------------------------------------------------------------------------------------------------

    click_continue = (By.XPATH, "//button[@id='buttonSubmit']")

    def CLICK_CONTINUE(self):
        a = wait_for_element(self.driver, *self.click_continue)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------