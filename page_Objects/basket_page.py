import time

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
import logging
from time import sleep

logger = logging.getLogger(__name__)

class Basket:

    basket_list =(By.XPATH, "//div[@class='page-wrapper']")
    your_item_list =(By.XPATH, "//div[@class='items']")
    order_summary_title =(By.XPATH, "//h2[@class='basket-summary__title']")

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

    click_go_to_checkout = (By.XPATH, "(//*[text()=' Go to checkout '])[1]")

    def CLICK_GO_TO_CHECKOUT(self):
        wait_for_element(self.driver, *self.basket_list)
        wait_for_element(self.driver, *self.your_item_list)
        wait_for_element(self.driver, *self.order_summary_title)
        a = wait_for_element(self.driver, *self.click_go_to_checkout)
        self.driver.execute_script("arguments[0].click();", a)

    #-------------------------------------------------------------------------------------------------------------------

    click_back_to_shopping = (By.XPATH, "//div[contains(@class,'flex-column')]/a")

    def CLICK_BACK_TO_SHOPPING(self):
        """Clicks the 'Go to Back to Shopping' button and proceeds to Shopfront page"""
        wait_for_element(self.driver, *self.basket_list)
        wait_for_element(self.driver, *self.your_item_list)
        wait_for_element(self.driver, *self.order_summary_title)
        a = wait_for_element(self.driver, *self.click_back_to_shopping)
        a.click()


    def VERIFY_BACK_TO_SHOPPING_BTN(self):  #to improve for better tracking test execution
        wait_for_element(self.driver, *self.basket_list)
        wait_for_element(self.driver, *self.your_item_list)
        wait_for_element(self.driver, *self.order_summary_title)
        try:
            a = wait_for_element(self.driver, *self.click_back_to_shopping)
            logger.info("'Back to shopping' button is visible")
        except TimeoutError:
            logger.warning("'Back to shopping' button is visible")

    #-------------------------------------------------------------------------------------------------------------------

    basket_item_price = (By.XPATH, "//div[contains(@class,'price')]/span")

    basket_subtotal = (By.XPATH, "(//div[contains(@class,'basket-description')]/span)[1]")

    def GET_BASKET_PRODUCT_PRICE(self):
        a = wait_for_element(self.driver, *self.basket_item_price).text
        return a

    def GET_BASKET_SUBTOTAL(self):
        a = wait_for_element(self.driver, *self.basket_subtotal).text
        return a

#-------------------------------------------
    back_to_shopfront_chevron_btn = (By.XPATH, "//button[@aria-label='Back to Shopfront']")

    def CLICK_CHEVRON_BACK_TO_SHOPFRONT(self):
        wait_for_element(self.driver, *self.basket_list)
        wait_for_element(self.driver, *self.your_item_list)
        wait_for_element(self.driver, *self.order_summary_title)
        a= wait_for_element(self.driver, *self.back_to_shopfront_chevron_btn)
        a.click()
#-----------------------------------------------

    save_for_later_butt = (By.XPATH, "//button[normalize-space(text())='Save for later']")
    save_for_later_sec = (By.ID, "collapseBookmarkedItems")

    def CLICK_SAVE_FOR_LATER(self):
        wait_for_element(self.driver, *self.basket_list)
        buttons = self.driver.find_elements(*self.save_for_later_buttons)
        for button in buttons:
            self.driver.execute_script("arguments[0].click();", button)
            wait_for_element(self.driver,*self.save_for_later_section)

    def VERIFY_IF_ITEM_IS_IN_SAVE_FOR_LATER_SECTION(self, product_name):
        wait_for_element(self.driver, *self.save_for_later_section)
        xpath = f"//div[@id='collapseBookmarkedItems']//a[contains(text(), '{product_name}')]"
        try:
            wait_for_element(self.driver, By.XPATH, xpath)
            return True
        except:
            return False

#-----------------------------------------------

    move_to_basket_buttons = (By.CSS_SELECTOR, "button.btn.btn-link.mr-3.move-to-basket")
    move_to_basket_section = (By.ID, "collapseBasketItems")
    basket_section = (By.CSS_SELECTOR, "div.basket-list")

    def CLICK_MOVE_TO_BASKET(self):
        time.sleep(4)
        wait_for_element(self.driver, *self.basket_section)
        buttons = self.driver.find_elements(*self.move_to_basket_buttons)
        for button in buttons:
            self.driver.execute_script("arguments[0].click();", button)
            wait_for_element(self.driver, *self.move_to_basket_section)

#-------------------------

    save_for_later_buttons = (By.XPATH, "//button[normalize-space(text())='Save for later']")
    save_for_later_section = (By.ID, "collapseBookmarkedItems")
    basket_lists = (By.ID, "basketItems")

    def click_first_save_for_later(self):
        wait_for_element(self.driver, *self.basket_list)
        buttons = self.driver.find_elements(*self.save_for_later_buttons)

        if buttons:
            self.driver.execute_script("arguments[0].click();", buttons[0])
            wait_for_element(self.driver, *self.save_for_later_section)
        else:
            raise Exception("No 'Save for later' buttons found.")

    def click_save_for_later_by_index(self, index):
        wait_for_element(self.driver, *self.basket_list)
        buttons = self.driver.find_elements(*self.save_for_later_buttons)

        if index < 0 or index >= len(buttons):
            raise IndexError("Invalid index for 'Save for later' button.")

        self.driver.execute_script("arguments[0].click();", buttons[index])
        wait_for_element(self.driver, *self.save_for_later_section)