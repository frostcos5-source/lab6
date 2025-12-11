# decorator_kwargs.py

from functools import wraps


def allow_only_kwargs(*allowed_keys):
    """
    Декоратор, який дозволяє викликати функцію
    тільки з певними іменами ключових аргументів.

    :param allowed_keys: перелік дозволених імен kwargs
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Перевіряємо, що всі передані ключі дозволені
            for key in kwargs:
                if key not in allowed_keys:
                    allowed_str = ", ".join(allowed_keys)
                    raise TypeError(
                        f"Ключовий аргумент '{key}' не дозволений. "
                        f"Дозволені лише: {allowed_str}"
                    )
            # Якщо все ок – викликаємо оригінальну функцію
            return func(*args, **kwargs)

        return wrapper

    return decorator
