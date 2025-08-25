from page_Objects.data_page            import Data
from page_Objects.address_details_page import Address_Details
from page_Objects.login_page           import Login
from data_test.dynamic_data import generate_first_name, generate_last_name, generate_fake_email
from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Pre_Login:


    def __init__(self, driver):
        self.driver = driver
        self.first_name = generate_first_name()
        self.last_name = generate_last_name()
        self.email_address = generate_fake_email(self.first_name, self.last_name)


    #-------------------------------------------------------------------------------------------------------------------

    input_email_address = (By.XPATH, "//input[contains(@id,'gigya-loginID')]")

    def INPUT_EMAIL_ADDRESS(self):
        a = wait_for_element(self.driver, *self.input_email_address)
        return a

    def INPUT_GUEST_USER_EMAIL_ADDRESS(self):
        i = Data (self.driver)
        a = wait_for_element(self.driver, *self.input_email_address)
        a.send_keys(self.email_address)
        return self.email_address

    def INPUT_EXISTING_USER_EMAIL_ADDRESS(self):
        i = Data (self.driver)
        self.INPUT_EMAIL_ADDRESS().send_keys(i.existing_user_email_address)

    #-------------------------------------------------------------------------------------------------------------------

    click_continue_to_checkout = (By.XPATH, "//input[@value='Continue to Checkout']")

    def CLICK_CONTINUE_TO_CHECKOUT(self):
        a = wait_for_element(self.driver, *self.click_continue_to_checkout)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------
    def LOGIN_GUEST_USER(self):
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()


    def INPUT_ADDRESS_DETAILS(self, country, address):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        a.INPUT_FIRST_NAME().send_keys(self.first_name)
        a.INPUT_LAST_NAME().send_keys(self.last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_COUNTRY(country)
        a.INPUT_SEARCH_ADDRESS().send_keys(address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()


    def LOGIN_BRAZIL_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_BRAZIL()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.brazil_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_CANADA_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_CANADA()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.canada_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_SWITZERLAND_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_SWITZERLAND()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.switzerland_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_SPAIN_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_SPAIN()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.spain_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_UNITED_KINGDOM_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_UNITED_KINGDOM()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.united_kingdom_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_PHILIPPINES_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        self.first_name = a.INPUT_FIRST_NAME().get_attribute('value')
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        self.last_name = a.INPUT_LAST_NAME().get_attribute('value')
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_PHILIPPINES()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.philippines_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        self.country = a.GET_COUNTRY()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_AUSTRALIA_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_AUSTRALIA()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.australia_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_NEW_ZEALAND_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_NEW_ZEALAND()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.new_zealand_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_INDIA_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_INDIA()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.india_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_UNITED_STATES_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_UNITED_STATES()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.united_states_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_GERMANY_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_GERMANY()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.germany_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_ITALY_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_ITALY()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.italy_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_MEXICO_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_MEXICO()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.mexico_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_POLAND_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_POLAND()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.poland_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_NETHERLANDS_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_NETHERLANDS()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.netherlands_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_PORTUGAL_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_PORTUGAL()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.portugal_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    def LOGIN_RUSSIA_GUEST_USER(self):
        a = Address_Details(self.driver)
        i = Data(self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.CLICK_SEARCH_ADDRESS()
        a.CLICK_CHANGE_COUNTRY()
        a.SELECT_RUSSIA()
        a.INPUT_SEARCH_ADDRESS().send_keys(i.russia_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        a.SELECT_ADDRESS()
        a.CLICK_REVIEW_ORDER()

    #-------------------------------------------------------------------------------------------------------------------

    def LOGIN_NON_STATE_GUEST_USER(self):
        a = Address_Details (self.driver)
        i = Data (self.driver)
        self.INPUT_GUEST_USER_EMAIL_ADDRESS()
        self.CLICK_CONTINUE_TO_CHECKOUT()
        a.INPUT_FIRST_NAME().send_keys(i.test_first_name)
        a.INPUT_LAST_NAME().send_keys(i.test_last_name)
        a.INPUT_COUNTRY().send_keys(i.test_country)
        a.SELECT_NEW_ZEALAND()
        a.INPUT_ADDRESS_LINE_1().send_keys(i.test_address_line_1)
        a.INPUT_ADDRESS_LINE_2().send_keys(i.test_address_line_2)
        a.INPUT_CITY().send_keys(i.test_city)
        a.INPUT_POSTCODE().send_keys(i.test_postcode)
        a.CLICK_REVIEW_ORDER()

    #-------------------------------------------------------------------------------------------------------------------

    def LOGIN_PHILIPPINES_EXISTING_USER(self):
        a = Login (self.driver)
        i = Data (self.driver)
        self.INPUT_EMAIL_ADDRESS().send_keys(i.existing_user_email_address)
        a.INPUT_PASSWORD().send_keys(i.existing_user_password)
        a.CLICK_SIGN_IN()

    #-------------------------------------------------------------------------------------------------------------------

    def SCROLL_TO_BOTTOM(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    #-------------------------------------------------------------------------------------------------------------------

