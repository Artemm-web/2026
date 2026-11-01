
# Лабораторна робота №3

products = [
    {"id": 1, "name": "Хліб", "price": 25.50, "stock": 20},
    {"id": 2, "name": "Молоко", "price": 42.00, "stock": 15},
    {"id": 3, "name": "Сир", "price": 85.90, "stock": 10},
    {"id": 4, "name": "Вода", "price": 18.00, "stock": 30}
]

cart = {}

admin_password = "1234"


def show_catalog():
    print("\nКАТАЛОГ ТОВАРІВ")

    sorted_products = sorted(products, key=lambda x: x["name"])

    for product in sorted_products:
        print(f'{product["id"]}. {product["name"]} - '
              f'{product["price"]:.2f} грн')


def add_to_cart():
    show_catalog()

    try:
        product_id = int(input("\nВведіть номер товару: "))
        amount = int(input("Введіть кількість: "))

        if amount <= 0:
            print("Кількість повинна бути більшою за 0")
            return

        product = next(
            (p for p in products if p["id"] == product_id), None
        )

        if product is None:
            print("Такого товару немає")
            return

        cart_amount = cart.get(product_id, 0)

        if cart_amount + amount > product["stock"]:
            print("Недостатньо товару на складі")
            return

        cart[product_id] = cart_amount + amount

        print("Товар додано до кошика")

    except ValueError:
        print("Потрібно вводити числа")


def show_cart():
    print("\nМІЙ КОШИК")

    if not cart:
        print("Кошик порожній")
        return

    total = 0

    for product_id, amount in cart.items():
        product = next(
            p for p in products if p["id"] == product_id
        )

        price = product["price"] * amount
        total += price

        print(f'{product["name"]} | Кількість: {amount} | '
              f'Ціна: {price:.2f} грн')

    print(f"\nЗагальна сума: {total:.2f} грн")


def remove_from_cart():
    show_cart()

    if not cart:
        return

    try:
        product_id = int(input("\nВведіть ID товару для видалення: "))

        if product_id in cart:
            del cart[product_id]
            print("Товар видалено з кошика")
        else:
            print("Такого товару немає в кошику")

    except ValueError:
        print("Потрібно вводити число")


def buy_products():
    if not cart:
        print("\nВаш кошик порожній")
        return

    show_cart()

    answer = input("\nПідтвердити покупку? (так/ні): ").lower()

    if answer != "так":
        print("Покупку скасовано")
        return

    for product_id, amount in cart.items():
        product = next(
            p for p in products if p["id"] == product_id
        )

        if amount > product["stock"]:
            print("Недостатньо товару на складі")
            return

    total = 0
    for product_id, amount in cart.items():
        product = next(
            p for p in products if p["id"] == product_id
        )

        product["stock"] -= amount
        total += product["price"] * amount

    cart.clear()

    print("\nПокупку успішно здійснено")
    print(f"До сплати: {total:.2f} грн")


def admin_login():
    password = input("\nВведіть пароль адміністратора: ")

    if password == admin_password:
        print("\nВхід успішний")
        admin_menu()
    else:
        print("Неправильний пароль")


def admin_menu():
    while True:
        print("\nАДМІНІСТРАТОР")
        print("1. Переглянути залишки товарів")
        print("2. Вийти з режиму адміністратора")

        choice = input("Ваш вибір: ")

        if choice == "1":
            print("\nЗАЛИШКИ НА СКЛАДІ")

            for product in products:
                print(f'{product["name"]} - '
                      f'{product["stock"]} шт.')

        elif choice == "2":
            print("Вихід з режиму адміністратора")
            break

        else:
            print("Неправильний вибір")


def main():
    while True:
        print("\nМІНІ МАГАЗИН")
        print("1. Переглянути каталог")
        print("2. Додати товар у кошик")
        print("3. Переглянути кошик")
        print("4. Видалити товар з кошика")
        print("5. Купити товари")
        print("6. Увійти як адміністратор")
        print("0. Вийти з магазину")

        choice = input("\nОберіть дію: ")

        if choice == "1":
            show_catalog()

        elif choice == "2":
            add_to_cart()

        elif choice == "3":
            show_cart()

        elif choice == "4":
            remove_from_cart()

        elif choice == "5":
            buy_products()

        elif choice == "6":
            admin_login()

        elif choice == "0":
            print("Дякуємо за відвідування магазину")
            break

        else:
            print("Неправильний вибір Спробуйте ще раз.")


main()