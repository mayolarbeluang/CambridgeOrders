from page_Objects.data_page import Data
from page_Objects.login_page import Login

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class Address_Details:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    input_first_name = (By.XPATH, "//input[@id='first_name']")

    def INPUT_FIRST_NAME(self):
        a = wait_for_element(self.driver, *self.input_first_name)
        return a

    def GET_FIRST_NAME(self):
        a = wait_for_element(self.driver, *self.input_first_name)
        return a.get_attribute("value")

    #-------------------------------------------------------------------------------------------------------------------

    input_last_name = (By.XPATH, "//input[@id='last_name']")

    def INPUT_LAST_NAME(self):
        a = wait_for_element(self.driver, *self.input_last_name)
        return a

    def GET_LAST_NAME(self):
        a = wait_for_element(self.driver, *self.input_last_name)
        return a.get_attribute("value")

    #-------------------------------------------------------------------------------------------------------------------

    search_address = (By.XPATH, "//input[@id='address_search']")

    def CLICK_SEARCH_ADDRESS(self):
        a = wait_for_element(self.driver, *self.search_address)
        a.click()
        sleep(5)

    def INPUT_SEARCH_ADDRESS(self):
        a = wait_for_element(self.driver, *self.search_address)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    input_country = (By.XPATH, "//input[@id='country']")

    def INPUT_COUNTRY(self):
        a = wait_for_element(self.driver, *self.input_country)
        return a

    def GET_COUNTRY(self):
        a = wait_for_element(self.driver, *self.input_country)
        return a.get_attribute('value')

    #-------------------------------------------------------------------------------------------------------------------

    input_address_line_1 = (By.XPATH, "//input[@id='street_1']")

    def INPUT_ADDRESS_LINE_1(self):
        a = wait_for_element(self.driver, *self.input_address_line_1)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    input_address_line_2 = (By.XPATH, "//input[@id='street_2']")

    def INPUT_ADDRESS_LINE_2(self):
        a = wait_for_element(self.driver, *self.input_address_line_2)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    input_city = (By.XPATH, "//input[@id='city']")

    def INPUT_CITY(self):
        a = wait_for_element(self.driver, *self.input_city)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    input_postcode = (By.XPATH, "//input[@id='postcode']")

    def INPUT_POSTCODE(self):
        a = wait_for_element(self.driver, *self.input_postcode)
        return a

    #-------------------------------------------------------------------------------------------------------------------

    click_change_country = (By.XPATH, "//span[text()='Change country']")

    def CLICK_CHANGE_COUNTRY(self):
        a = wait_for_element(self.driver, *self.click_change_country)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    select_brazil           = (By.XPATH, "//li[@countrycode='bra']")
    select_canada           = (By.XPATH, "//li[@countrycode='can']")
    select_switzerland      = (By.XPATH, "//li[@countrycode='che']")
    select_spain            = (By.XPATH, "//li[@countrycode='esp']")
    select_united_kingdom   = (By.XPATH, "//li[@countrycode='gbr']")
    select_philippines      = (By.XPATH, "//li[@countrycode='phl']")
    select_australia        = (By.XPATH, "//li[@countrycode='aus']")
    select_new_zealand      = (By.XPATH, "//li[@countrycode='nzl'] | //a[text()='New Zealand']")
    select_india            = (By.XPATH, "//li[@countrycode='ind']")
    select_united_states    = (By.XPATH, "//li[@countrycode='usa']")
    select_germany          = (By.XPATH, "//li[@countrycode='deu']")
    select_italy            = (By.XPATH, "//li[@countrycode='ita']")
    select_mexico           = (By.XPATH, "//li[@countrycode='mex']")
    select_poland           = (By.XPATH, "//li[@countrycode='pol']")
    select_netherlands      = (By.XPATH, "//li[@countrycode='nld']")
    select_portugal         = (By.XPATH, "//li[@countrycode='prt']")
    select_russia           = (By.XPATH, "//li[@countrycode='rus']")



    def SELECT_COUNTRY(self,select_country):
        a = wait_for_element(self.driver, *select_country)
        a.click()

    def SELECT_BRAZIL(self):
        a = wait_for_element(self.driver, *self.select_brazil)
        a.click()


    def SELECT_CANADA(self):
        a = wait_for_element(self.driver, *self.select_canada)
        a.click()

    def SELECT_SWITZERLAND(self):
        a = wait_for_element(self.driver, *self.select_switzerland)
        a.click()


    def SELECT_SPAIN(self):
        a = wait_for_element(self.driver, *self.select_spain)
        a.click()


    def SELECT_UNITED_KINGDOM(self):
        a = wait_for_element(self.driver, *self.select_united_kingdom)
        a.click()


    def SELECT_PHILIPPINES(self):
        a = wait_for_element(self.driver, *self.select_philippines)
        a.click()


    def SELECT_AUSTRALIA(self):
        a = wait_for_element(self.driver, *self.select_australia)
        a.click()


    def SELECT_NEW_ZEALAND(self):
        a = wait_for_element(self.driver, *self.select_new_zealand)
        a.click()

    def SELECT_INDIA(self):
        a = wait_for_element(self.driver, *self.select_india)
        a.click()

    def SELECT_UNITED_STATES(self):
        a = wait_for_element(self.driver, *self.select_united_states)
        a.click()

    def SELECT_GERMANY(self):
        a = wait_for_element(self.driver, *self.select_germany)
        a.click()

    def SELECT_ITALY(self):
        a = wait_for_element(self.driver, *self.select_italy)
        a.click()

    def SELECT_MEXICO(self):
        a = wait_for_element(self.driver, *self.select_mexico)
        a.click()

    def SELECT_POLAND(self):
        a = wait_for_element(self.driver, *self.select_poland)
        a.click()

    def SELECT_NETHERLANDS(self):
        a = wait_for_element(self.driver, *self.select_netherlands)
        a.click()

    def SELECT_PORTUGAL(self):
        a = wait_for_element(self.driver, *self.select_portugal)
        a.click()

    def SELECT_RUSSIA(self):
        a = wait_for_element(self.driver, *self.select_russia)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    select_address = (By.XPATH, "//ul[@class='c2a_results']/li[1]")

    def SELECT_ADDRESS(self):
        a = wait_for_element(self.driver, *self.select_address)
        a.click()
        sleep(10)

    #-------------------------------------------------------------------------------------------------------------------

    get_subtotal = (By.XPATH, "(//*[contains(text(),'item')])[2]/span")

    def GET_ADDRESS_DETAILS_SUBTOTAL(self):
        a = wait_for_element(self.driver, *self.get_subtotal).text
        return a

    #-------------------------------------------------------------------------------------------------------------------

    click_review_order = (By.XPATH, "//*[contains(text(),'Review order')]")

    def CLICK_REVIEW_ORDER(self):
        a = wait_for_element(self.driver, *self.click_review_order)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    click_back_to_shopping = (By.XPATH, "(//a[contains(text(),'Back')])[1]")

    def CLICK_BACK_TO_SHOPPING(self):
        a = wait_for_element(self.driver, *self.click_back_to_shopping)
        a.click()

    #-------------------------------------------------------------------------------------------------------------------

    def COMPLETE_ADDRESS_DETAILS(self, login):
        a = login
        i = Data( self.driver)
        assert a.first_name == self.GET_FIRST_NAME()
        assert a.last_name  == self.GET_LAST_NAME()
        assert a.country    == self.GET_COUNTRY()
        self.CLICK_SEARCH_ADDRESS()
        self.CLICK_CHANGE_COUNTRY()
        self.SELECT_PHILIPPINES()
        self.INPUT_SEARCH_ADDRESS().send_keys(i.philippines_address)
        sleep(5)
        self.SCROLL_TO_BOTTOM()
        self.SELECT_ADDRESS()
        self.CLICK_REVIEW_ORDER()

    #-------------------------------------------------------------------------------------------------------------------

    def SCROLL_TO_BOTTOM(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    #-------------------------------------------------------------------------------------------------------------------
