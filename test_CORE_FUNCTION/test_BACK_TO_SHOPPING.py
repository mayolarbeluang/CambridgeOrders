from utilities.baseclass import baseclass
import pytest

from page_Objects.data_page             import Data
from page_Objects.shopfront_page        import Shopfront
from page_Objects.basket_page           import Basket
from page_Objects.pre_login_page        import Pre_Login
from page_Objects.address_details_page  import Address_Details
from page_Objects.review_order_page     import Review_Order
from page_Objects.order_status_page     import Order_Status
from utilities.utils import parse_price



@pytest.mark.usefixtures("setup")
@pytest.mark.google_pay
class Test_BACK_TO_SHOPPING_EXISTING_USER(baseclass):

    def test_Test_BACK_TO_SHOPPING_EXISTING_USER(self):

        a = Shopfront    (self.driver)
        b = Basket       (self.driver)
        c = Pre_Login    (self.driver)
        d = Review_Order (self.driver)
        e = Order_Status (self.driver)

        a.ADD_TO_CART_TEST_AND_TRAIN_B2_FIRST_SELF_STUDY()

        a.CLICK_CART()

        b.CLICK_BACK_TO_SHOPPING()

        a.CLICK_CART()

        b.CLICK_GO_TO_CHECKOUT()

        c.LOGIN_PHILIPPINES_EXISTING_USER()

        d.CLICK_BACK_TO_SHOPPING()

        a.CLICK_CART()

        b.CLICK_GO_TO_CHECKOUT()

        d.PAY_VIA_FRICTIONLESS_MASTERCARD()

        e.CLICK_BACK_TO_SHOPPING()

class Test_BACK_TO_SHOPPING_GUEST_USER(baseclass):

    def test_BACK_TO_SHOPPING_GUEST_USER(self):

        a = Shopfront       (self.driver)
        b = Basket          (self.driver)
        c = Pre_Login       (self.driver)
        d = Address_Details (self.driver)
        e = Review_Order    (self.driver)
        f = Order_Status    (self.driver)

        a.ADD_TO_CART_TEST_AND_TRAIN_B2_FIRST_SELF_STUDY()

        a.CLICK_CART()

        b.CLICK_BACK_TO_SHOPPING()

        a.CLICK_CART()

        b.CLICK_GO_TO_CHECKOUT()

        c.INPUT_GUEST_USER_EMAIL_ADDRESS()

        d.CLICK_BACK_TO_SHOPPING()

        a.CLICK_CART()

        b.CLICK_GO_TO_CHECKOUT()

        c.LOGIN_PHILIPPINES_GUEST_USER()

        e.CLICK_BACK_TO_SHOPPING()

        a.CLICK_CART()

        b.CLICK_GO_TO_CHECKOUT()

        c.LOGIN_PHILIPPINES_GUEST_USER()

        e.PAY_VIA_FRICTIONLESS_MASTERCARD()

        f.CLICK_BACK_TO_SHOPPING()
