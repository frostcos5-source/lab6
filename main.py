# main.py

from decorator_kwargs import allow_only_kwargs


@allow_only_kwargs("name", "age")
def show_user_info(**kwargs):
    """
    Проста функція, яка виводить інформацію про користувача.
    Викликати її можна тільки з ключами 'name' та 'age'.
    """
    name = kwargs.get("name", "Невідомо")
    age = kwargs.get("age", "Невідомий вік")
    print(f"Користувач: {name}, вік: {age}")


if __name__ == "__main__":
    # Коректний виклик – тільки дозволені ключі
    show_user_info(name="Іван", age=20)

    # Некоректний виклик – буде помилка TypeError
    # розкоментуй, щоб перевірити
    # show_user_info(name="Іван", age=20, city="Київ")
