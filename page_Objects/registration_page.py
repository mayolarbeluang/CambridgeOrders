from page_Objects.data_page import Data

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Registration:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    input_first_name = (By.XPATH, "(//input[contains(@id,'gigya-textbox')])[1]")

    def INPUT_FIRST_NAME(self):
        a = wait_for_element(self.driver, *self.input_first_name)
        return a

    def GET_FIRST_NAME(self):
        a = wait_for_element(self.driver, *self.input_first_name)
        return a.get_attribute('value')

    #-------------------------------------------------------------------------------------------------------------------

    input_last_name = (By.XPATH, "(//input[contains(@id,'gigya-textbox')])[2]")

    def INPUT_LAST_NAME(self):
        a = wait_for_element(self.driver, *self.input_last_name)
        return a

    def GET_LAST_NAME(self):
        a = wait_for_element(self.driver, *self.input_last_name)
        return a.get_attribute('value')

    #-------------------------------------------------------------------------------------------------------------------

    input_email_address = (By.XPATH, "//input[contains(@id,'gigya-loginID')]")

    def INPUT_EMAIL_ADDRESS(self):
        a = wait_for_element(self.driver, *self.input_email_address)
        return a

    def GET_EMAIL_ADDRESS(self):
        a = wait_for_element(self.driver, *self.input_email_address)
        return a.get_attribute('value')

    #-------------------------------------------------------------------------------------------------------------------

    input_password = (By.XPATH, "(//input[contains(@id,'gigya-password')])[1]")

    def INPUT_PASSWORD(self):
        a = wait_for_element(self.driver, *self.input_password)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    input_confirm_password = (By.XPATH, "(//input[contains(@id,'gigya-password')])[2]")

    def INPUT_CONFIRM_PASSWORD(self):
        a = wait_for_element(self.driver, *self.input_confirm_password)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    select_country = (By.XPATH, "(//option[@value=' PH'])[3]")

    def SELECT_COUNTRY(self):
        a = wait_for_element(self.driver, *self.select_country)
        a.click()

    def GET_COUNTRY(self):
        a = wait_for_element(self.driver, *self.select_country)
        return a.text

    #-------------------------------------------------------------------------------------------------------------------

    click_checkbox = (By.XPATH, "//input[contains(@id,'checkbox')]")

    def CLICK_CHECKBOX(self):
        a = wait_for_element(self.driver, *self.click_checkbox)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    click_continue = (By.XPATH, "//input[@value='Continue']")

    def CLICK_CONTINUE(self):
        a = wait_for_element(self.driver, *self.click_continue)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    input_verification_code = (By.XPATH, "//input[contains(@id,'gigya-textbox')]")

    def INPUT_VERIFICATION_CODE(self):
        a = wait_for_element(self.driver, *self.input_verification_code)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    click_verify = (By.XPATH, "//input[@value='Verify']")

    def CLICK_VERIFY(self):
        a = wait_for_element(self.driver, *self.click_verify)
        a.click()
        sleep(15)

    #-------------------------------------------------------------------------------------------------------------------
