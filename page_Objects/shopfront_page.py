import time

from page_Objects.data_page import Data

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Shopfront:
    product_list_wrapper = (By.ID, "product-list-wrapper")

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    click_cart = (By.XPATH, "//button[contains(@class,'cart')]")

    def CLICK_CART(self):
        a = wait_for_element(self.driver, *self.click_cart)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    click_user_profile = (By.XPATH, "//button[contains(@id,'toggle')]")

    def CLICK_USER_PROFILE(self):
        a = wait_for_element(self.driver, *self.click_user_profile)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    click_sign_in = (By.XPATH, "//a[text()=' Sign in']")

    def CLICK_SIGN_IN(self):
        a = wait_for_element(self.driver, *self.click_sign_in)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    def ADD_TO_CART(self, product_name):
        self.INPUT_PRODUCT().send_keys(product_name)
        self.CLICK_ADD_TO_CART()

    def BUY_NOW(self, product_name):
        wait_for_element(self.driver, *self.product_list_wrapper)
        self.INPUT_PRODUCT().send_keys(product_name)
        self.CLICK_BUY_NOW()

    def GET_ACCESS(self, product_name):
        self.INPUT_PRODUCT().send_keys(product_name)
        self.CLICK_GET_ACCESS()

    #-------------------------------------------------------------------------------------------------------------------

    input_product = (By.XPATH, "//div[@class='search-bar']/form/input")

    def INPUT_PRODUCT(self):
        a = wait_for_element(self.driver, *self.input_product)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    click_add_to_cart = (By.XPATH, "//button[contains(@class,'add')]")

    def CLICK_ADD_TO_CART(self):
        a = wait_for_element(self.driver, *self.click_add_to_cart)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    click_buy_now = (By.XPATH, "//button[contains(@class,'buy')]")

    def CLICK_BUY_NOW(self):
        a = wait_for_element(self.driver, *self.click_buy_now)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    click_get_access = (By.XPATH, "//button[contains(@class,'buy')]")

    def CLICK_GET_ACCESS(self):
        a = wait_for_element(self.driver, *self.click_get_access)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    def ADD_TO_CART_TEST_AND_TRAIN_B2_FIRST_SELF_STUDY(self):
        wait_for_element(self.driver, *self.product_list_wrapper)
        i = Data (self.driver)
        self.INPUT_PRODUCT().send_keys(i.test_and_train_b2_first_self_study)
        self.CLICK_ADD_TO_CART()

    #-------------------------------------------------------------------------------------------------------------------

    def BUY_NOW_TEST_AND_TRAIN_B2_FIRST_SELF_STUDY(self):
        wait_for_element(self.driver, *self.product_list_wrapper)
        i = Data (self.driver)
        self.INPUT_PRODUCT().send_keys(i.test_and_train_b2_first_self_study)
        self.CLICK_BUY_NOW()

    #-------------------------------------------------------------------------------------------------------------------

    def GET_ACCESS_FREE_PRODUCT_1(self):
        i = Data(self.driver)
        self.INPUT_PRODUCT().send_keys(i.free_product_1)
        self.CLICK_GET_ACCESS()


    get_price = (By.XPATH, "//*[contains(@class,'price')]")

    def GET_PRICE(self):
        a = wait_for_element(self.driver, *self.get_price).text
        for prefix in ["CA$", "US$", "AU$", "NZ$"]:
            if prefix in a:
                a = a.replace(prefix + " ", prefix).replace(prefix, prefix[:2] + " $")
        if a.startswith("€"):
            a = a.replace("€ ", "€")
            a = a.replace(".", ",", 1)
        if a.startswith("£"):
            a = a.replace("£ ", "£")
        return a



    currency_dropdown = (By.XPATH, "//div[contains(@id,'vs4')]")

    aud   = (By.XPATH, "//*[contains(text(),'AUD')]")
    cad   = (By.XPATH, "//*[contains(text(),'CAD')]")
    nzd   = (By.XPATH, "//*[contains(text(),'NZD')]")
    gbp   = (By.XPATH, "//*[contains(text(),'GBP')]")
    usd_e = (By.XPATH, "//*[contains(text(),'USD-E')]")
    usd_n = (By.XPATH, "//*[contains(text(),'USD-N')]")
    eur_c = (By.XPATH, "//*[contains(text(),'EUR-C')]")
    eur_i = (By.XPATH, "//*[contains(text(),'EUR-I')]")

    def CLICK_CURRENCY_DROPDOWN(self):
        a = wait_for_element(self.driver, *self.currency_dropdown)
        a.click()

    def CLICK_CURRENCY(self, currency):
        a = wait_for_element(self.driver, *currency)
        a.click()

    def SELECT_CURRENCY(self, currency):
        self.CLICK_CURRENCY_DROPDOWN()
        self.CLICK_CURRENCY(currency)

    #---------------------------------------

    basket_icon_button = (By.XPATH, "//span[@class='count font-weight-bold']")

    def GET_BASKET_COUNT(self):
        a = wait_for_element(self.driver,*self.basket_icon_button)
        b =a.text
        return print(b)
    #-------------------------------------------------------------------------------------------------------------------
    shopfront_title = (By.XPATH, "//h1[normalize-space()='Dummy Shopfront']")

    def verify_shopfront_title(self):
        a = wait_for_element(self.driver, *self.shopfront_title)
        return a.is_displayed()

