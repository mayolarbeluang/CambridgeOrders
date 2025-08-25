
import pytest

from page_Objects.data_page             import Data
from page_Objects.shopfront_page        import Shopfront
from page_Objects.basket_page           import Basket
from page_Objects.pre_login_page        import Pre_Login
from page_Objects.address_details_page  import Address_Details
from page_Objects.review_order_page     import Review_Order
from page_Objects.order_status_page     import Order_Status

"""
Scenario:
Verify that the back to shopping button is visible and functional for a guest user on the basket page.

Details:
- User type: Guest
- Expected behavior: Button is visible, clickable, and redirects to the shopfront page.
"""

class dataclass:
    def GET_AUSTRALIA_TEST_DATA(self):
        a = Shopfront(self.driver)
        b = Basket(self.driver)
        c = Pre_Login(self.driver)
        d = Address_Details(self.driver)
        e = Review_Order(self.driver)
        f = Order_Status(self.driver)
        i = Data(self.driver)

        currency = a.aud
        product  = i.test_and_train_b2_first_self_study
        country  = d.select_australia
        address  = i.australia_address
        return a, b, c, d, e, f, i, currency, product, country, address

@pytest.mark.usefixtures("setup")
@pytest.mark.google_pay
class Test_AUSTRALIA_CARD(baseclass, dataclass):
    def test_AUSTRALIA_CARD(self):
        a, b, c, d, e, f, i, currency, product, country, address = self.GET_AUSTRALIA_TEST_DATA()

        a.SELECT_CURRENCY(currency)

        a.ADD_TO_CART(product)

        item_price = a.GET_PRICE()

        a.CLICK_CART()

        assert item_price == b.GET_BASKET_PRODUCT_PRICE()
        assert item_price == b.GET_BASKET_SUBTOTAL()

        b.CLICK_BACK_TO_SHOPPING()

        a.verify_shopfront_title()
