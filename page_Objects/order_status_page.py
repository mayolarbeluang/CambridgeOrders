from page_Objects.data_page         import Data
from page_Objects.registration_page import Registration
from page_Objects.mailsac_page      import Mailsac
from page_Objects.pre_login_page    import Pre_Login
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Order_Status:

    your_items_title = (By.XPATH, "//h2[@class='product-list-title mt-2']")

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    click_your_receipt = (By.XPATH, "//button[@data-toggle='collapse' and @data-target='#collapsePurchaseList']")

    def CLICK_YOUR_RECEIPT(self):
        # Wait for the section title to ensure the page is ready
        wait_for_element(self.driver, *self.your_items_title)

        # Re-locate the toggle button just before clicking
        try:
            a = wait_for_element(self.driver, *self.click_your_receipt)
            self.driver.execute_script("arguments[0].click();", a)
        except StaleElementReferenceException:
            # Re-locate and retry once if the element went stale
            a = wait_for_element(self.driver, *self.click_your_receipt)
            self.driver.execute_script("arguments[0].click();", a)

    #-------------------------------------------------------------------------------------------------------------------

    get_order_number = (By.XPATH, "//div[@id='collapsePurchaseList']/div/p[2]")

    def GET_ORDER_NUMBER(self):
        self.CLICK_YOUR_RECEIPT()
        a = wait_for_element(self.driver, *self.get_order_number)
        return a.text

    #-------------------------------------------------------------------------------------------------------------------

    click_create_cambridge_account = (By.XPATH, "//button[contains(text(),'Create')]")

    def CLICK_CREATE_CAMBRIDGE_ACCOUNT(self):
        a = wait_for_element(self.driver, *self.click_create_cambridge_account)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    click_back_to_shopping = (By.XPATH, "//button[contains(text(),'Back')]")

    def CLICK_BACK_TO_SHOPPING(self):
        a = wait_for_element(self.driver, *self.click_back_to_shopping)
        a.click()
        sleep(10)

    #-------------------------------------------------------------------------------------------------------------------

    def COMPLETE_ACCOUNT_CREATION(self, pre_login):
        a = Registration(self.driver)
        b = Mailsac(self.driver)
        c = pre_login
        i = Data(self.driver)
        main_window = self.driver.window_handles[0]
        self.CLICK_CREATE_CAMBRIDGE_ACCOUNT()
        registration_window = self.driver.window_handles[1]
        self.driver.switch_to.window(registration_window)
        self.driver.execute_script("window.onbeforeunload = null;")
        assert c.first_name    == a.GET_FIRST_NAME()
        assert c.last_name     == a.GET_LAST_NAME()
        assert c.email_address == a.GET_EMAIL_ADDRESS()
        assert c.country       == a.GET_COUNTRY()
        a.INPUT_PASSWORD().send_keys(i.password)
        a.INPUT_CONFIRM_PASSWORD().send_keys(i.password)
        a.CLICK_CHECKBOX()
        a.CLICK_CONTINUE()
        self.driver.execute_script("window.open('https://mailsac.com/login');")
        mailsac_window = self.driver.window_handles[2]
        self.driver.switch_to.window(mailsac_window)
        b.INPUT_USERNAME()
        b.INPUT_PASSWORD()
        b.CLICK_SIGN_IN()
        if not hasattr(pre_login, "email_address"):
            raise AttributeError("pre_login instance does not have 'email_address' set.")
        b.INPUT_EMAIL_ADDRESS().send_keys(pre_login.email_address)
        b.CLICK_CHECK_THE_MAIL()
        b.VIEW_VERIFICATION_EMAIL()
        verification_code = b.GET_VERIFICATION_CODE()
        self.driver.switch_to.window(registration_window)
        a.INPUT_VERIFICATION_CODE().send_keys(verification_code)
        a.CLICK_VERIFY()
        self.driver.switch_to.window(main_window)

    #-------------------------------------------------------------------------------------------------------------------

    receipt_subtotal = (By.XPATH, "//*[contains(@class,'receipt-description')]/div/div/div[2]/span")

    receipt_ordertotal = (By.XPATH, "//p[contains(text(),'Order Total')]/following-sibling::span")

    def GET_RECEIPT_SUBTOTAL(self):
        a = wait_for_element(self.driver, *self.receipt_subtotal).text
        return a

    def GET_RECEIPT_ORDERTOTAL(self):
        a = wait_for_element(self.driver, *self.receipt_ordertotal).text
        return a