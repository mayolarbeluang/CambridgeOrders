from page_Objects.data_page         import Data
from page_Objects.registration_page import Registration
from page_Objects.mailsac_page      import Mailsac

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Login:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    click_create_account = (By.XPATH, "//a[contains(@id,'create-account')]")

    def CLICK_CREATE_ACCOUNT(self):
        a = wait_for_element(self.driver, *self.click_create_account)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    def CREATE_AN_ACCOUNT(self):
        i = Data         (self.driver)
        a = Registration (self.driver)
        b = Mailsac      (self.driver)
        email_address = i.test_email_address
        main_window = self.driver.window_handles[0]
        self.CLICK_CREATE_ACCOUNT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        self.first_name = a.INPUT_FIRST_NAME().get_attribute('value')
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        self.last_name = a.INPUT_LAST_NAME().get_attribute('value')
        a.INPUT_EMAIL_ADDRESS().send_keys(email_address)
        a.INPUT_PASSWORD().send_keys(i.password)
        a.INPUT_CONFIRM_PASSWORD().send_keys(i.password)
        a.SELECT_COUNTRY()
        self.country = a.GET_COUNTRY()
        a.CLICK_CHECKBOX()
        a.CLICK_CONTINUE()
        self.driver.execute_script("window.open('https://mailsac.com/login');")
        mailsac_window = self.driver.window_handles[1]
        self.driver.switch_to.window(mailsac_window)
        b.INPUT_USERNAME()
        b.INPUT_PASSWORD()
        b.CLICK_SIGN_IN()
        b.INPUT_EMAIL_ADDRESS().send_keys(email_address)
        b.CLICK_CHECK_THE_MAIL()
        b.VIEW_VERIFICATION_EMAIL()
        verification_code = b.GET_VERIFICATION_CODE()
        self.driver.switch_to.window(main_window)
        a.INPUT_VERIFICATION_CODE().send_keys(verification_code)
        a.CLICK_VERIFY()

    #-------------------------------------------------------------------------------------------------------------------

    input_password = (By.XPATH, "//input[contains(@id,'gigya-password')]")

    def INPUT_PASSWORD(self):
        a = wait_for_element(self.driver, *self.input_password)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    click_sign_in = (By.XPATH, "//input[@value='Sign in']")

    def CLICK_SIGN_IN(self):
        a = wait_for_element(self.driver, *self.click_sign_in)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------


