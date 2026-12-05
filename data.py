from faker import Faker
fake = Faker("ru_RU")

def generate_user_data():
    return {
        "name": fake.first_name(),
        "email": fake.unique.email(),
        "password": fake.password(
            length=10,
            special_chars=False,
            digits=True,
            upper_case=True,
            lower_case=True
        )
    }