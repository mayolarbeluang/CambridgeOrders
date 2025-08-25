import json

class ProductCatalog:
    def __init__(self, driver=None, file_path="products_filtered.json"):
        self.driver = driver

    discounts = [
        {"type": "all product discount", "code": "C001", "value": 25},
        {"type": "specific product discount", "code": "C002", "value": 25},
        {"type": "invalid discount", "code": "C003", "expected message": "Please enter a valid discount code as we don't recognise this one"},
        {"type": "expired discount", "code": "C004", "expected message": "Sorry, this code has expired"},
        {"type": "free shipping", "code": "C005"}
    ]

    def get_discount_code_by_type(self, discount_type):
        for discount in self.discounts:
            if discount["type"] == discount_type:
                return discount["code"]
        return None

    def get_discount_error_by_type(self, discount_type):
        for discount in self.discounts:
            if discount["type"] == discount_type:
                return discount["expected message"]
        return None

    payment_methods = {
        "cards": [
            {
                "card_type": "Visa",
                "card_number": "4917 6100 0000 0000",
                "expiry_date": "03/30",
                "cvv": "737",
                "cardholder_name": "John Doe"
            },
            {
                "card_type": "Visa Frictionless",
                "card_number": "4111 1120 1426 7661",
                "expiry_date": "12/30",
                "cvv": "737",
                "cardholder_name": "John Doe"
            },
            {
                "card_type": "Mastercard",
                "card_number": "5454 5454 5454 5454",
                "expiry_date": "03/30",
                "cvv": "737",
                "cardholder_name": "John Doe"
            },
            {
                "card_type": "Mastercard Frictionless",
                "card_number": "5200 0000 0000 2235",
                "expiry_date": "03/30",
                "cvv": "737",
                "cardholder_name": "John Doe"
            },
            {
                "card_type": "Amex",
                "card_number": "3400 000000 02534",
                "expiry_date": "03/30",
                "cvv": "737",
                "cardholder_name": "John Doe"
            },
            {
                "card_type": "Amex Frictionless",
                "card_number": "3400 000000 02708",
                "expiry_date": "03/30",
                "cvv": "737",
                "cardholder_name": "John Doe"
            }
            ,
            {
                "card_type": "Failed Card",
                "card_number": "4456 5300 0000 1104",
                "expiry_date": "03/2030",
                "cvv": "321",
                "cardholder_name": "John Doe"
            }
        ],
        "digital_wallets": {
            "google_pay":[
                { "email_address": "test@gabriel.com",
                  "password": "12345678",
                }
            ],
            "paypal":[
                { "email_address": "testautocambridge01@gmail.com",
                  "password": "test1234",
                }
            ]
        }
    }


