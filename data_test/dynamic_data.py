from faker import Faker

fake = Faker()

def generate_first_name():
    return fake.first_name()

def generate_last_name():
    return fake.last_name()

def generate_fake_email(first_name, last_name):
    domain = "mailsac.com"
    return f"QA{first_name.lower()}.{last_name.lower()}@{domain}"
