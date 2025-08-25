from page_Objects.data_page import Data

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Google_Pay:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    input_email_address = (By.XPATH, "//input[@type='email']")

    def INPUT_EMAIL_ADDRESS(self):
        i = Data (self.driver)
        a = wait_for_element(self.driver, *self.input_email_address)
        return a.send_keys(i.google_pay_email_address)

    #-------------------------------------------------------------------------------------------------------------------

    click_next = (By.XPATH, "//span[text()='Next']")

    def CLICK_NEXT(self):
        a = wait_for_element(self.driver, *self.click_next)
        a.click()
        sleep(15)

    #-------------------------------------------------------------------------------------------------------------------

    input_password = (By.XPATH, "//input[@type='password']")

    def INPUT_PASSWORD(self):
        i = Data(self.driver)
        a = wait_for_element(self.driver, *self.input_password)
        return a.send_keys(i.google_pay_password)

    #-------------------------------------------------------------------------------------------------------------------

    payment_method_frame = (By.XPATH, "//iframe[contains(@id,'dIframe')]")

    def PAYMENT_METHOD_FRAME(self):
        a = wait_for_element(self.driver, *self.payment_method_frame)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    click_payment_method = (By.XPATH, "(//img[contains(@alt,'list of payment methods')])[1]")

    def CLICK_PAYMENT_METHOD(self):
        a = wait_for_element(self.driver, *self.click_payment_method)
        a.click()
        sleep(10)

    #-------------------------------------------------------------------------------------------------------------------

    select_ca_credit_mastercard = (By.XPATH, "(//div[text()='ca_mastercard_credit'])[3]")

    def SELECT_CA_CREDIT_MASTERCARD(self):
        a = wait_for_element(self.driver, *self.select_ca_credit_mastercard)
        a.click()
        sleep(5)

    #-------------------------------------------------------------------------------------------------------------------

    click_continue = (By.XPATH, "//button")

    def CLICK_CONTINUE(self):
        a = wait_for_element(self.driver, *self.click_continue)
        a.click()
        sleep(15)
