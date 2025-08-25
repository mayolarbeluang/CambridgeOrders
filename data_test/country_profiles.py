from selenium.webdriver.common.by import By
from utilities.wait import wait_for_element
from time import sleep

class CountryProfile:
    billing_addresses = {
        "Brazil": "123 Avenida Paulista",
        "Canada": "123 Quebec",
        "Switzerland": "123 Bahnhofstrasse",
        "Spain": "123 Calle Gran Via",
        "United Kingdom": "123 Baker Street",
        "Philippines": "123 San Antonio",
        "Australia": "123 The Rocks",
        "New Zealand": "123 Queen Street",
        "India": "123 Connaught Place",
        "United States": "123 United States",
        "Germany": "123 Unter den Linden",
        "Italy": "123 Via Alessandro Stradella",
        "Mexico": "123 Avenida Reforma",
        "Poland": "123 Nowy Swiat",
        "Netherlands": "123 Wielingenstraat",
        "Portugal": "123 Cieklin",
        "Russia": "123 M"
    }

    billing_profiles = {
        "Brazil": {
            "country": "Brazil",
            "city": "Test City",
            "state": "Acre",
            "postcode": "12345678"
        },
        "Canada": {
            "country": "Canada",
            "city": "Test City",
            "state": "Ontario",
            "postcode": "M5V 2T6"
        },
        "India": {
            "country": "India",
            "city": "Test City",
            "state": "Jharkhand",
            "postcode": "814112"
        },
        "Italy": {
            "country": "Italy",
            "city": "Test City",
            "state": "Bologna",
            "postcode": "40132"
        },
        "Mexico": {
            "country": "Mexico",
            "city": "Test City",
            "state": "Michoacan",
            "postcode": "60110"
        },
        "Netherlands": {
            "country": "Netherlands",
            "city": "Test City",
            "state": "Noord-Brabant",
            "postcode": "5662 VN"
        },
        "Philippines": {
            "country": "Philippines",
            "city": "QA City",
            "state": "Calabarzon",
            "postcode": "4001"
        },
        "Poland": {
            "country": "Poland",
            "city": "Test City",
            "state": "Woj. Mazowieckie",
            "postcode": "09-130"
        },
        "Portugal": {
            "country": "Portugal",
            "city": "Test City",
            "state": "Vila Real",
            "postcode": "5400-189"
        },
        "Russian Federation": {
            "country": "Russian Federation",
            "city": "Test City",
            "state": "Центральный федеральный округ",
            "postcode": "121596"
        },
        "Spain": {
            "country": "Spain",
            "city": "Test City",
            "state": "Sevilla",
            "postcode": "41004"
        },
        "Switzerland": {
            "country": "Switzerland",
            "city": "Test City",
            "state": "Solothurn",
            "postcode": "2544"
        },
        "United Kingdom": {
            "country": "United Kingdom",
            "city": "Test City",
            "state": "England",
            "postcode": "SW1A 1AA"
        },
        "United States": {
            "country": "United States",
            "city": "Test City",
            "state": "California",
            "postcode": "90210"
        },
        "Türkiye": {
            "country": "Türkiye",
            "city": "Bolvadin",
            "state": "Afyonkarahisar",
            "postcode": "03302"
        },
        "Unknown": {},
        "China": {
            "country": "China",
            "city": "Beijing",
            "state": "Beijing",
            "postcode": "100027"
        },
        "Vatican City": {
            "country": "Vatican City",
            "city": "Città del Vaticano",
            "state": "Città del Vaticano",
            "postcode": "00073"
        },
        "Australia": {
            "country": "Australia",
            "city": "Test City",
            "state": "New South Wales",
            "postcode": "2000"
        },
        "France": {
            "country": "France",
            "city": "Test City",
            "state": "Seine-et-Marnea",
            "postcode": "77330"
        },
        "New Zealand": {
            "country": "New Zealand",
            "city": "Test City",
            "state": "Auckland",
            "postcode": "1010"
        }
    }

