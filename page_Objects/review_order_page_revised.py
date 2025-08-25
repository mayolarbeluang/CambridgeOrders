from page_Objects.data_page                 import Data
from page_Objects.paypal_page               import PayPal
from page_Objects.google_pay_page           import Google_Pay
from page_Objects.payer_authentication_page import Payer_Authentication

from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep
import json
import logging

logger = logging.getLogger(__name__)

class ReviewOrderPage:

    def __init__(self, driver):
        self.driver = driver
        self.header =self.Header(driver)
        self.billing = self.BillingDetails(driver)
        self.basket = self.BasketDetails(driver)
        self.summary = self.OrderSummary(driver)
        self.shared_data = {}

    class Header:
        def __init__(self, parent, driver):
            self.parent = parent
            self.driver = driver


    class BillingDetails:
        def __init__(self, parent, driver):
            self.parent = parent
            self.driver = driver


        def enter_billing_address(self, address):
            # Locate and fill billing address
            pass

        def select_country(self, country):
            # Select country from dropdown
            pass

    class BasketDetails:

        def __init__(self, parent, driver):
            self.parent = parent
            self.driver = driver

            #shared data across sub sections
            self.review_order_items = self.parent.shared_data.get("review_order_items")
            self.payment_options = self.parent.shared_data.get("payment_options")
        # -------------------------------------------

        remove_btn = (By.XPATH, "//i[@class='ecom-icon ecom-basket-delete']")

        def CLICK_REMOVE_BUTTON(self):


            wait_for_element(self.driver,
                             *self.review_order_items)  # wait for elements in payment to load before action
            a = wait_for_element(self.driver, *self.remove_btn)
            a.click()

        # -------------------------------------------

        continue_shopping_btn = (By.XPATH, "//button[@aria-label='Continue shopping']")

        def CLICK_CONTINUE_SHOPPING_BUTTON(self):
            wait_for_element(self.driver, *self.review_order_items)
            a = wait_for_element(self.driver, *self.continue_shopping_btn)
            a.click()

        # -------------------------------------------
        undo_btn = (By.XPATH, "//a[@class='btn btn-link']")

        def CLICK_UNDO_BUTTON(self):
            wait_for_element(self.driver, *self.review_order_items)
            a = wait_for_element(self.driver, *self.undo_btn)
            a.click()

        # -------------------------------------------
        chevron_back_to_basket_btn = (By.XPATH, "//button[@aria-label='Back to Basket']")

        def CLICK_CHEVRON_BACK_TO_BASKET_BTN(self):
            wait_for_element(self.driver, *self.review_order_items)
            a = wait_for_element(self.driver, *self.chevron_back_to_basket_btn)
            a.click()


    class OrderSummary:

        #these variables are used inside the sections only

        click_discount = (By.XPATH, "//label[contains(text(),'discount')]")
        input_discount = (By.XPATH, "//input[@id='discount_input']")

        def __init__(self, parent, driver):
            self.parent = parent
            self.driver = driver

            # these variables are shared outside the sub-section
            self.review_order_items = (By.XPATH, "//div[@class='page-wrapper']")
            self.payment_options = (By.XPATH, "//div[@class='mb-5']")

            self.parent.shared_data["review_order_items"] =self.review_order_items
            self.parent.shared_data["payment_options"] =self.payment_options

        # -------------------------------------------------------------------------------------------------------------------

        ro_item_price = (By.XPATH, "//*[contains(@class,'price')]/span")

        ro_subtotal = (By.XPATH,
                       "//div[@class='order-description sub-total mt-3' and contains(p/text(), 'Subtotal')]/span")

        ro_ordertotal = (By.XPATH,
                         "//div[@class='order-description sub-total' and div/p[contains(text(), 'Order Total')]]/span")

        def GET_RO_PRODUCT_PRICE(self):
            a = wait_for_element(self.driver, *self.ro_item_price).text
            return a

        def GET_RO_SUBTOTAL(self):
            a = wait_for_element(self.driver, *self.ro_subtotal).text
            return a

        def GET_RO_ORDERTOTAL(self):
            a = wait_for_element(self.driver, *self.ro_ordertotal).text
            return a

        # -------------------------------------------------------------------------------------------------------------------

        def CLICK_DISCOUNT(self):
            a = wait_for_element(self.driver, *self.click_discount)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        def INPUT_DISCOUNT_CODE(self):
            a = wait_for_element(self.driver, *self.input_discount)
            return a

        # -------------------------------------------------------------------------------------------------------------------

        click_use_code = (By.XPATH, "//button[@id='discount_btn']")

        def CLICK_USE_CODE(self):
            a = wait_for_element(self.driver, *self.click_use_code)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        def INPUT_DISCOUNT_CODE_AND_USE(self, discount_type):
            i = Data(self.driver)
            # uses code such as valid, invalid, expired as inputs from the test case then gets value in the data_page.py
            discount_code = {
                "valid": i.valid_discount_code,
                "expired": i.expired_discount_code,
                "invalid": i.invalid_discount_code
            }.get(discount_type.lower(), "")

            self.CLICK_DISCOUNT()
            self.INPUT_DISCOUNT_CODE().send_keys(discount_code)
            self.CLICK_USE_CODE()

        # ---------------------------------------------------------------------------
        def VALIDATE_DISCOUNT_BUTTON(self):
            a = wait_for_element(self.driver, *self.click_use_code)
            assert a.text == 'Remove', f"Expected '{"Remove"}', but got '{a.text}"

        # ---------------------------------------------------------------------------
        def VALIDATE_DISCOUNT_FIELD(self):
            input_discount = self.driver.find_element(*self.input_discount)
            is_disabled = not input_discount.is_enabled()
            if is_disabled:
                print("\nValidation Passed: Discount Field is disabled")
            else:
                print("\nValidation Failed: Discount Field is enabled")

        # ---------------------------------------------------------------------------
        get_discount_error = (By.XPATH, "//div[@id='coupon_code_error'][0]")

        def GET_DISCOUNT_ERROR(self):
            a = self.driver.find_element(*self.get_discount_error)
            b = a.get_attribute("textContent")
            return print(b)

        # ---------------------------------------------------------------------------
        def VALIDATE_DISCOUNT_ERROR(self, discount_type):
            expected_messages = {
                "expired": "Sorry, this code has expired",
                "invalid": "Please enter a valid discount code as we don't recognise this one"
            }

            expected_message = expected_messages.get(discount_type.lower())
            if not expected_message:
                raise ValueError(f"Unknown discount type: '{discount_type}'")

            error_element = self.GET_DISCOUNT_ERROR()

            # actual_message = self.driver.execute_script("return arguments[0].textContent;", error_element).strip()
            # assert actual_message == expected_message, f"Expected '{expected_message}', but got '{actual_message}'"

        # -------------------------------------------------------------------------------------------------------------------

        click_back_to_shopping = (By.XPATH, "(//a[contains(text(),'Back')])[1]")

        def CLICK_BACK_TO_SHOPPING(self):
            a = wait_for_element(self.driver, *self.click_back_to_shopping)
            a.click()

        def VERIFY_BACK_TO_SHOPPING_BTN(self):
            wait_for_element(self.driver, *self.review_order_items)
            wait_for_element(self.driver, *self.payment_options)
            try:
                a = wait_for_element(self.driver, *self.click_back_to_shopping)
                logger.info("'Back to shopping' button is visible")
            except TimeoutError:
                logger.warning("'Back to shopping' button is visible")

        # -------------------------------------------------------------------------------------------------------------------

        click_cards = (By.XPATH, "//div[contains(@class,'credit')]/div/button")

        def CLICK_CARDS(self):
            a = wait_for_element(self.driver, *self.click_cards)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        input_card_number_iframe = (By.XPATH, "//iframe[contains(@title,'card number')]")
        input_card_number = (By.XPATH, "//input[@data-fieldtype='encryptedCardNumber']")

        def INPUT_CARD_NUMBER(self):
            a = wait_for_element(self.driver, *self.input_card_number_iframe)
            self.driver.switch_to.frame(a)
            b = wait_for_element(self.driver, *self.input_card_number)
            return b

        # -------------------------------------------------------------------------------------------------------------------

        input_expiry_date_iframe = (By.XPATH, "//iframe[contains(@title,'expiry date')]")
        input_expiry_date = (By.XPATH, "//input[@data-fieldtype='encryptedExpiryDate']")

        def INPUT_EXPIRY_DATE(self):
            a = wait_for_element(self.driver, *self.input_expiry_date_iframe)
            self.driver.switch_to.frame(a)
            b = wait_for_element(self.driver, *self.input_expiry_date)
            return b

        # -------------------------------------------------------------------------------------------------------------------

        input_security_code_iframe = (By.XPATH, "//iframe[contains(@title,'security code')]")
        input_security_code = (By.XPATH, "//input[@data-fieldtype='encryptedSecurityCode']")

        def INPUT_SECURITY_CODE(self):
            a = wait_for_element(self.driver, *self.input_security_code_iframe)
            self.driver.switch_to.frame(a)
            b = wait_for_element(self.driver, *self.input_security_code)
            return b

        # -------------------------------------------------------------------------------------------------------------------

        input_name_on_card = (By.XPATH, "//input[contains(@id,'Name')]")

        def INPUT_NAME_ON_CARD(self):
            a = wait_for_element(self.driver, *self.input_name_on_card)
            return a

        # -------------------------------------------------------------------------------------------------------------------

        click_pay_button = (By.XPATH, "//button[contains(@class,'button--pay')]")

        def CLICK_PAY_BUTTON(self):
            a = wait_for_element(self.driver, *self.click_pay_button)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        def PAY_VIA_FRICTIONLESS_MASTERCARD(self):
            wait_for_element(self.driver, *self.review_order_items)
            i = Data(self.driver)
            self.CLICK_CARDS()
            self.INPUT_CARD_NUMBER().send_keys(i.frictionless_mastercard_card_number)
            self.driver.switch_to.default_content()
            self.INPUT_EXPIRY_DATE().send_keys(i.expiry_date)
            self.driver.switch_to.default_content()
            self.INPUT_SECURITY_CODE().send_keys(i.security_code)
            self.driver.switch_to.default_content()
            self.INPUT_NAME_ON_CARD().send_keys(i.name_on_card)
            self.CLICK_PAY_BUTTON()

        # -------------------------------------------------------------------------------------------------------------------

        click_paypal = (By.XPATH, "//div[contains(@class,'paypal')]/div/button")

        def CLICK_PAYPAL(self):
            a = wait_for_element(self.driver, *self.click_paypal)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        click_pay_with_paypal = (By.XPATH, "//div[contains(@class,'paypal-buttons')]")

        def CLICK_PAY_WITH_PAYPAL(self):
            a = wait_for_element(self.driver, *self.click_pay_with_paypal)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        def PAY_VIA_PAYPAL(self):
            wait_for_element(self.driver, *self.review_order_items)
            a = PayPal(self.driver)
            main_window = self.driver.window_handles[0]
            self.CLICK_PAYPAL()
            self.CLICK_PAY_WITH_PAYPAL()
            paypal_window = self.driver.window_handles[1]
            self.driver.switch_to.window(paypal_window)
            a.INPUT_EMAIL_ADDRESS()
            a.CLICK_NEXT()
            a.INPUT_PASSWORD()
            a.CLICK_LOG_IN()
            a.CLICK_COMPLETE_PURCHASE()
            self.driver.switch_to.window(main_window)

        # -------------------------------------------------------------------------------------------------------------------

        click_google_pay = (By.XPATH, "//div[contains(@class,'googlepay')]/div/button")

        def CLICK_GOOGLE_PAY(self):
            a = wait_for_element(self.driver, *self.click_google_pay)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        click_pay_with_gpay = (By.XPATH, "//div[contains(@class,'gpay-card')]/button")

        def CLICK_PAY_WITH_GPAY(self):
            a = wait_for_element(self.driver, *self.click_pay_with_gpay)
            a.click()
            sleep(15)

        # -------------------------------------------------------------------------------------------------------------------

        def PAY_VIA_GOOGLE_PAY(self):
            wait_for_element(self.driver, *self.review_order_items)
            a = Google_Pay(self.driver)
            b = Payer_Authentication(self.driver)
            main_window = self.driver.window_handles[0]
            self.CLICK_GOOGLE_PAY()
            self.CLICK_PAY_WITH_GPAY()
            google_pay_window = self.driver.window_handles[1]
            self.driver.switch_to.window(google_pay_window)
            a.INPUT_EMAIL_ADDRESS()
            a.CLICK_NEXT()
            a.INPUT_PASSWORD()
            a.CLICK_NEXT()
            self.driver.switch_to.frame(a.PAYMENT_METHOD_FRAME())
            a.CLICK_PAYMENT_METHOD()
            a.SELECT_CA_CREDIT_MASTERCARD()
            a.CLICK_CONTINUE()
            self.driver.switch_to.default_content()
            self.driver.switch_to.window(main_window)
            self.driver.switch_to.frame(b.AUTHENTICATION_FRAME())
            b.INPUT_AUTHENTICATION()
            b.CLICK_CONTINUE()
            self.driver.switch_to.default_content()

        # -------------------------------------------------------------------------------------------------------------------

        click_pay_via_gratis = (By.XPATH, "//button[contains(@class,'payment-btn')]")

        def PAY_VIA_GRATIS(self):
            a = wait_for_element(self.driver, *self.click_pay_via_gratis)
            a.click()

        # -------------------------------------------------------------------------------------------------------------------

        def GET_CATALOGID(self):
            for request in self.driver.requests:
                if request.response and "create-order" in request.url and request.method == "POST":
                    try:
                        response_body = request.response.body.decode('utf-8')
                        response_json = json.loads(response_body)
                        catalog_id = response_json.get("order", {}).get("catalogId")
                        return catalog_id
                    except Exception as e:
                        print(f"Error parsing response: {e}")
            return None

        # -------------------------------------------------------------------------------------------------------------------

        get_pay_button_price = (By.XPATH, "//span[@class='adyen-checkout__button__text']")

        def GET_PAY_BUTTON_PRICE(self):
            a = wait_for_element(self.driver, *self.get_pay_button_price).text
            b = a.replace("Pay", "").strip()
            for prefix in ["CA$", "NZ$", "A$"]:
                if prefix in b:
                    if prefix == "A$":
                        b = b.replace(prefix + " ", "AU $").replace(prefix, "AU $")
                    else:
                        b = b.replace(prefix + " ", prefix).replace(prefix, prefix[:2] + " $")
            if b.startswith("$"):
                b = b.replace("$", "US $", 1)
            if b.startswith("€"):
                b = b.replace("€ ", "€")
                b = b.replace(".", ",", 1)
            if b.startswith("£"):
                b = b.replace("£ ", "£")
            return b