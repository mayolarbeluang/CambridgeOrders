from page_Objects.data_page import Data

from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Mailsac:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    input_username = (By.XPATH, "//input[@name='username']")

    def INPUT_USERNAME(self):
        i = Data (self.driver)
        a = wait_for_element(self.driver, *self.input_username)
        return a.send_keys(i.mailsac_username)

    #-------------------------------------------------------------------------------------------------------------------

    input_password = (By.XPATH, "//input[@name='password']")

    def INPUT_PASSWORD(self):
        i = Data (self.driver)
        a = wait_for_element(self.driver, *self.input_password)
        return a.send_keys(i.mailsac_password)

    #-------------------------------------------------------------------------------------------------------------------

    click_sign_in = (By.XPATH, "//button[text()='Sign In']")

    def CLICK_SIGN_IN(self):
        a = wait_for_element(self.driver, *self.click_sign_in)
        a.click()
        sleep(5)

    #-------------------------------------------------------------------------------------------------------------------

    input_email_address = (By.XPATH, "//div[@class='choose-inbox']/input[1]")

    def INPUT_EMAIL_ADDRESS(self):
        a = wait_for_element(self.driver, *self.input_email_address)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    click_check_the_mail = (By.XPATH, "//button[contains(@class,'btn-primary')]")

    def CLICK_CHECK_THE_MAIL(self):
        a = wait_for_element(self.driver, *self.click_check_the_mail)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    view_verification_email = (By.XPATH, "(//div[contains(text(),'Verification')])[2]")

    def VIEW_VERIFICATION_EMAIL(self):
        try:
            a = wait_for_element(self.driver, *self.view_verification_email)
            a.click()
        except (TimeoutException, ElementClickInterceptedException, AttributeError):
            self.driver.refresh()
            a = wait_for_element(self.driver, *self.view_verification_email)
            a.click()

    #-------------------------------------------------------------------------------------------------------------------

    get_verification_code = (By.XPATH, "//div[@id='text-container']/p")

    def GET_VERIFICATION_CODE(self):
        a = wait_for_element(self.driver, *self.get_verification_code)
        return a.text
