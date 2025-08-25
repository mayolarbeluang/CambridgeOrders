from user_types import UserType
from country_profiles import CountryProfile
from dynamic_data import generate_fake_email

def create_user_profile(user_type: UserType, country: str):
    billing = CountryProfile.billing_profiles.get(country)
    if not billing:
        raise ValueError(f"No billing profile found for country: {country}")
    return {
        "email": generate_fake_email(),
        "user_type": user_type.value,
        "billing": billing
    }
