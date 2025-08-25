import random
import time

class Data:

    def __init__(self, driver):
        self.driver = driver

    #-------------------------------------------------------------------------------------------------------------------

        self.test_email_address = f"asher.liam{self.generated_5_digit_unique_number()}@mailsac.com"

    #-------------------------------------------------------------------------------------------------------------------

    def generated_5_digit_unique_number(self):
        random_number = random.randint(10000, 99999) # Generate a random 5-digit number
        unique_number = f"{random_number}{int(time.time() * 1000)}" # Append a timestamp to ensure uniqueness
        return unique_number[:5]  # Return only the first 5 digits

    #-------------------------------------------------------------------------------------------------------------------

    test_and_train_b2_first_self_study = 'Test & Train B2 First Self-Study'
    test_and_train_c1_advance_self_study ='Test & Train C1 Advanced Self-Study'

    free_product_1                     = 'Free Product 1'
    physical_product_1                 = 'Physical Product 1'

    test_first_name     = 'Asher'
    test_last_name      = 'Liam'
    test_country        = 'New Zealand'
    test_address_line_1 = 'PO Box 78002'
    test_address_line_2 = 'Grey Lynn'
    test_city           = 'Auckland'
    test_postcode       = '1245'

    brazil_address         = '123 Avenida Paulista'
    canada_address         = '123 Quebec'
    switzerland_address    = '123 Bahnhofstrasse'
    spain_address          = '123 Calle Gran Via'
    united_kingdom_address = '123 Baker Street'
    philippines_address    = '123 San Antonio'
    australia_address      = '123 The Rocks'
    new_zealand_address    = '123 Queen Street'
    india_address          = '123 Connaught Place'
    united_states_address  = '123 United States'
    germany_address        = '123 Unter den Linden'
    italy_address          = '123 Via Alessandro Stradella'
    mexico_address         = '123 Avenida Reforma'
    poland_address         = '123 Nowy Swiat'
    netherlands_address    = '123 Wielingenstraat'
    portugal_address       = '123 Cieklin'
    russia_address         = '123 M'

    frictionless_mastercard_card_number = '5555 3412 4444 1115'
    expiry_date                         = '0330'
    security_code                       = '737'
    name_on_card                        = 'Asher Liam'

    mailsac_username = 'jgabriel'
    mailsac_password = 'k3vB*sCgLa'

    google_pay_email_address = 'testautocambridge01@gmail.com'
    google_pay_password      = 'TestCambridge!123'

    paypal_email_address = 'tester01@gabriel.com'
    paypal_password      = 'Cambridge123!'

    authentication = 'password'

    password = 'Cambridge123!'

    valid_discount_code   = 'C001'
    invalid_discount_code = 'C003'
    expired_discount_code = 'C004'

    existing_user_email_address = 'john.gabriel@cambridge.org'
    existing_user_password      = 'k3vB*sCgLa'

















    bra_first_name             = 'Bra'
    bra_last_name              = 'Guest'
    bra_country                = 'Brazil'
    bra_billing_address_line_1 = 'Test Address 1'
    bra_billing_address_line_2 = 'Test Address 2'
    bra_city                   = 'Test City'
    bra_state                  = 'Acre'
    bra_postcode               = '12345678'

    can_first_name             = 'Can'
    can_last_name              = 'Guest'
    can_country                = 'Canada'
    can_billing_address_line_1 = 'Test Address 1'
    can_billing_address_line_2 = 'Test Address 2'
    can_city                   = 'Test City'
    can_state                  = 'Quebec'
    can_postcode               = 'J0B 3E3'

    ind_first_name             = 'Ind'
    ind_last_name              = 'Guest'
    ind_country                = 'India'
    ind_billing_address_line_1 = 'Test Address 1'
    ind_billing_address_line_2 = 'Test Address 2'
    ind_city                   = 'Test City'
    ind_state                  = 'Jharkhand'
    ind_postcode               = '814112'

    ita_first_name             = 'Ita'
    ita_last_name              = 'Guest'
    ita_country                = 'Italy'
    ita_billing_address_line_1 = 'Test Address 1'
    ita_billing_address_line_2 = 'Test Address 2'
    ita_city                   = 'Test City'
    ita_state                  = 'Bologna'
    ita_postcode               = '40132'

    mex_first_name             = 'Mex'
    mex_last_name              = 'Guest'
    mex_country                = 'Mexico'
    mex_billing_address_line_1 = 'Test Address 1'
    mex_billing_address_line_2 = 'Test Address 2'
    mex_city                   = 'Test City'
    mex_state                  = 'Michoacan'
    mex_postcode               = '60110'

    nld_first_name             = 'Nld'
    nld_last_name              = 'Guest'
    nld_country                = 'Netherlands'
    nld_billing_address_line_1 = 'Test Address 1'
    nld_billing_address_line_2 = 'Test Address 2'
    nld_city                   = 'Test City'
    nld_state                  = 'Noord-Brabant'
    nld_postcode               = '5662 VN'

    phl_first_name             = 'Phl'
    phl_last_name              = 'Guest'
    phl_country                = 'Philippines'
    phl_billing_address_line_1 = 'Test Address 1'
    phl_billing_address_line_2 = 'Test Address 2'
    phl_city                   = 'Test City'
    phl_state                  = 'Zamboanga Peninsula'
    phl_postcode               = '7000'

    pol_first_name             = 'Pol'
    pol_last_name              = 'Guest'
    pol_country                = 'Poland'
    pol_billing_address_line_1 = 'Test Address 1'
    pol_billing_address_line_2 = 'Test Address 2'
    pol_city                   = 'Test City'
    pol_state                  = 'Woj. Mazowieckie'
    pol_postcode               = '09-130'

    prt_first_name             = 'Prt'
    prt_last_name              = 'Guest'
    prt_country                = 'Portugal'
    prt_billing_address_line_1 = 'Test Address 1'
    prt_billing_address_line_2 = 'Test Address 2'
    prt_city                   = 'Test City'
    prt_state                  = 'Vila Real'
    prt_postcode               = '5400-189'

    rus_first_name             = 'Rus'
    rus_last_name              = 'Guest'
    rus_country                = 'Russian Federation'
    rus_billing_address_line_1 = 'Test Address 1'
    rus_billing_address_line_2 = 'Test Address 2'
    rus_city                   = 'Test City'
    rus_state                  = 'Центральный федеральный округ'
    rus_postcode               = '121596'

    esp_first_name             = 'Esp'
    esp_last_name              = 'Guest'
    esp_country                = 'Spain'
    esp_billing_address_line_1 = 'Test Address 1'
    esp_billing_address_line_2 = 'Test Address 2'
    esp_city                   = 'Test City'
    esp_state                  = 'Sevilla'
    esp_postcode               = '41004'

    che_first_name             = 'Che'
    che_last_name              = 'Guest'
    che_country                = 'Switzerland'
    che_billing_address_line_1 = 'Test Address 1'
    che_billing_address_line_2 = 'Test Address 2'
    che_city                   = 'Test City'
    che_state                  = 'Solothurn'
    che_postcode               = '2544'

    gbr_first_name             = 'Gbr'
    gbr_last_name              = 'Guest'
    gbr_country                = 'United Kingdom'
    gbr_billing_address_line_1 = 'Test Address 1'
    gbr_billing_address_line_2 = 'Test Address 2'
    gbr_city                   = 'Test City'
    gbr_state                  = 'County Armagh'
    gbr_postcode               = 'BT61 0BN'

    usa_first_name             = 'Usa'
    usa_last_name              = 'Guest'
    usa_country                = 'United States'
    usa_billing_address_line_1 = 'Test Address 1'
    usa_billing_address_line_2 = 'Test Address 2'
    usa_city                   = 'Test City'
    usa_state                  = 'New York'
    usa_postcode               = '12534-1719'









































    # existing_user_bra_email_address = 'bra@mailsac.com'
    # existing_user_can_email_address = 'can@mailsac.com'
    # existing_user_che_email_address = 'che@mailsac.com'
    # existing_user_esp_email_address = 'esp@mailsac.com'
    # existing_user_gbr_email_address = 'gbr@mailsac.com'
    # existing_user_ind_email_address = 'ind@mailsac.com'
    # existing_user_ita_email_address = 'ita@mailsac.com'
    # existing_user_mex_email_address = 'mex@mailsac.com'
    # existing_user_nld_email_address = 'nld@mailsac.com'
    # existing_user_phl_email_address = 'phl@mailsac.com'
    # existing_user_pol_email_address = 'pol@mailsac.com'
    # existing_user_prt_email_address = 'prt@mailsac.com'
    # existing_user_rus_email_address = 'rus@mailsac.com'
    # existing_user_usa_email_address = 'usa@mailsac.com'
    #
    # bra_password = 'Cambridge123!'
    # can_password = 'Cambridge123!'
    # che_password = 'Cambridge123!'
    # esp_password = 'Cambridge123!'
    # gbr_password = 'Cambridge123!'
    # ind_password = 'Cambridge123!'
    # ita_password = 'Cambridge123!'
    # mex_password = 'Cambridge123!'
    # nld_password = 'Cambridge123!'
    # phl_password = 'Cambridge123!'
    # pol_password = 'Cambridge123!'
    # prt_password = 'Cambridge123!'
    # rus_password = 'Cambridge123!'
    # usa_password = 'Cambridge123!'
    #
    # guest_user_bra_email_address = 'bra.guest@mailsac.com'
    # guest_user_can_email_address = 'can.guest@mailsac.com'
    # guest_user_che_email_address = 'che.guest@mailsac.com'
    # guest_user_esp_email_address = 'esp.guest@mailsac.com'
    # guest_user_gbr_email_address = 'gbr.guest@mailsac.com'
    # guest_user_ind_email_address = 'ind.guest@mailsac.com'
    # guest_user_ita_email_address = 'ita.guest@mailsac.com'
    # guest_user_mex_email_address = 'mex.guest@mailsac.com'
    # guest_user_nld_email_address = 'nld.guest@mailsac.com'
    # guest_user_phl_email_address = 'phl.guest@mailsac.com'
    # guest_user_pol_email_address = 'pol.guest@mailsac.com'
    # guest_user_prt_email_address = 'prt.guest@mailsac.com'
    # guest_user_rus_email_address = 'rus.guest@mailsac.com'
    # guest_user_usa_email_address = 'usa.guest@mailsac.com'

    # guest_user_bra_first_name             = 'Bra'
    # guest_user_bra_last_name              = 'Guest'
    # guest_user_bra_country                = 'Brazil'
    # guest_user_bra_billing_address_line_1 = 'Test Address 1'
    # guest_user_bra_billing_address_line_2 = 'Test Address 2'
    # guest_user_bra_city                   = 'Test City'
    # guest_user_bra_state                  = 'Acre'
    # guest_user_bra_postcode               = '12345678'
    #
    # guest_user_can_first_name             = 'Can'
    # guest_user_can_last_name              = 'Guest'
    # guest_user_can_country                = 'Canada'
    # guest_user_can_billing_address_line_1 = 'Test Address 1'
    # guest_user_can_billing_address_line_2 = 'Test Address 2'
    # guest_user_can_city                   = 'Test City'
    # guest_user_can_state                  = 'Quebec'
    # guest_user_can_postcode               = 'J0B 3E3'
    #
    # guest_user_ind_first_name             = 'Ind'
    # guest_user_ind_last_name              = 'Guest'
    # guest_user_ind_country                = 'India'
    # guest_user_ind_billing_address_line_1 = 'Test Address 1'
    # guest_user_ind_billing_address_line_2 = 'Test Address 2'
    # guest_user_ind_city                   = 'Test City'
    # guest_user_ind_state                  = 'Jharkhand'
    # guest_user_ind_postcode               = '814112'
    #
    # guest_user_ita_first_name             = 'Ita'
    # guest_user_ita_last_name              = 'Guest'
    # guest_user_ita_country                = 'Italy'
    # guest_user_ita_billing_address_line_1 = 'Test Address 1'
    # guest_user_ita_billing_address_line_2 = 'Test Address 2'
    # guest_user_ita_city                   = 'Test City'
    # guest_user_ita_state                  = 'Bologna'
    # guest_user_ita_postcode               = '40132'
    #
    # guest_user_mex_first_name             = 'Mex'
    # guest_user_mex_last_name              = 'Guest'
    # guest_user_mex_country                = 'Mexico'
    # guest_user_mex_billing_address_line_1 = 'Test Address 1'
    # guest_user_mex_billing_address_line_2 = 'Test Address 2'
    # guest_user_mex_city                   = 'Test City'
    # guest_user_mex_state                  = 'Michoacan'
    # guest_user_mex_postcode               = '60110'
    #
    # guest_user_nld_first_name             = 'Nld'
    # guest_user_nld_last_name              = 'Guest'
    # guest_user_nld_country                = 'Netherlands'
    # guest_user_nld_billing_address_line_1 = 'Test Address 1'
    # guest_user_nld_billing_address_line_2 = 'Test Address 2'
    # guest_user_nld_city                   = 'Test City'
    # guest_user_nld_state                  = 'Noord-Brabant'
    # guest_user_nld_postcode               = '5662 VN'
    #
    # guest_user_phl_first_name             = 'Phl'
    # guest_user_phl_last_name              = 'Guest'
    # guest_user_phl_country                = 'Philippines'
    # guest_user_phl_billing_address_line_1 = 'Test Address 1'
    # guest_user_phl_billing_address_line_2 = 'Test Address 2'
    # guest_user_phl_city                   = 'Test City'
    # guest_user_phl_state                  = 'Zamboanga Peninsula'
    # guest_user_phl_postcode               = '7000'
    #
    # guest_user_pol_first_name             = 'Pol'
    # guest_user_pol_last_name              = 'Guest'
    # guest_user_pol_country                = 'Poland'
    # guest_user_pol_billing_address_line_1 = 'Test Address 1'
    # guest_user_pol_billing_address_line_2 = 'Test Address 2'
    # guest_user_pol_city                   = 'Test City'
    # guest_user_pol_state                  = 'Woj. Mazowieckie'
    # guest_user_pol_postcode               = '09-130'
    #
    # guest_user_prt_first_name             = 'Prt'
    # guest_user_prt_last_name              = 'Guest'
    # guest_user_prt_country                = 'Portugal'
    # guest_user_prt_billing_address_line_1 = 'Test Address 1'
    # guest_user_prt_billing_address_line_2 = 'Test Address 2'
    # guest_user_prt_city                   = 'Test City'
    # guest_user_prt_state                  = 'Vila Real'
    # guest_user_prt_postcode               = '5400-189'
    #
    # guest_user_rus_first_name             = 'Rus'
    # guest_user_rus_last_name              = 'Guest'
    # guest_user_rus_country                = 'Russian Federation'
    # guest_user_rus_billing_address_line_1 = 'Test Address 1'
    # guest_user_rus_billing_address_line_2 = 'Test Address 2'
    # guest_user_rus_city                   = 'Test City'
    # guest_user_rus_state                  = 'Центральный федеральный округ'
    # guest_user_rus_postcode               = '121596'
    #
    # guest_user_esp_first_name             = 'Esp'
    # guest_user_esp_last_name              = 'Guest'
    # guest_user_esp_country                = 'Spain'
    # guest_user_esp_billing_address_line_1 = 'Test Address 1'
    # guest_user_esp_billing_address_line_2 = 'Test Address 2'
    # guest_user_esp_city                   = 'Test City'
    # guest_user_esp_state                  = 'Sevilla'
    # guest_user_esp_postcode               = '41004'
    #
    # guest_user_che_first_name             = 'Che'
    # guest_user_che_last_name              = 'Guest'
    # guest_user_che_country                = 'Switzerland'
    # guest_user_che_billing_address_line_1 = 'Test Address 1'
    # guest_user_che_billing_address_line_2 = 'Test Address 2'
    # guest_user_che_city                   = 'Test City'
    # guest_user_che_state                  = 'Solothurn'
    # guest_user_che_postcode               = '2544'
    #
    # guest_user_gbr_first_name             = 'Gbr'
    # guest_user_gbr_last_name              = 'Guest'
    # guest_user_gbr_country                = 'United Kingdom'
    # guest_user_gbr_billing_address_line_1 = 'Test Address 1'
    # guest_user_gbr_billing_address_line_2 = 'Test Address 2'
    # guest_user_gbr_city                   = 'Test City'
    # guest_user_gbr_state                  = 'County Armagh'
    # guest_user_gbr_postcode               = 'BT61 0BN'
    #
    # guest_user_usa_first_name             = 'Usa'
    # guest_user_usa_last_name              = 'Guest'
    # guest_user_usa_country                = 'United States'
    # guest_user_usa_billing_address_line_1 = 'Test Address 1'
    # guest_user_usa_billing_address_line_2 = 'Test Address 2'
    # guest_user_usa_city                   = 'Test City'
    # guest_user_usa_state                  = 'New York'
    # guest_user_usa_postcode               = '12534-1719'


    amex_challenge_card_number    = '3400 000000 02534'
    amex_frictionless_card_number = '3400 000000 02708'

    mastercard_challenge_card_number    = '5200 0000 0000 2151'
    mastercard_frictionless_card_number = '5200 0000 0000 2235'

    visa_challenge_card_number    = '4456 5300 0000 1096'
    visa_frictionless_card_number = '4456 5300 0000 1005'

    expiry_date_month = '12'
    expiry_date_year  = '24'

    security_code = '123'

    otp = '1234'

    paypal_email_address = 'test@gabriel.com'
    paypal_password = '12345678'


    eexpected_messages = {
            "expired": "Sorry, this code has expired",
            "invalid": "Please enter a valid discount code as we don't recognise this one"
        }
