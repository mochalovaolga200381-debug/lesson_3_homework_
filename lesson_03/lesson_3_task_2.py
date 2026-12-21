from smartphone import Smartphone

catalog = [
    Smartphone("Samsung", "Galaxy S21", "+79991112233"),
    Smartphone("Apple", "iPhone 13", "+79994445566"),
    Smartphone("Xiaomi", "Redmi Note 10", "+79997778899"),
    Smartphone("Nokia", "3310", "+79990001122"),
    Smartphone("Sony", "Xperia 1", "+79993334455"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.number}")
