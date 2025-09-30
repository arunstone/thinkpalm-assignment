from faker import Faker

fake = Faker()

def generate_user_data():
    """Generate a fake user record."""
    return {
        "name": fake.name(),
        "email": fake.email(),
        "address": fake.address(),
        "phone": fake.phone_number(),
        "company": fake.company()
    }

def generate_login_data():
    """Generate fake login credentials."""
    return {
        "username": fake.user_name(),
        "password": fake.password(length=10)
    }

def generate_product_data():
    """Generate fake product info."""
    return {
        "product_name": fake.word().title(),
        "price": round(fake.random_number(digits=5) / 100, 2),
        "description": fake.sentence(),
        "sku": fake.uuid4()
    }

def generate_custom_data(fields):
    """Generate a dict with custom fields using Faker."""
    return {field: getattr(fake, "word")() if field != "email" else fake.email() for field in fields}
