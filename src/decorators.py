from functools import wraps
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def log(
    filename: str | None = None,
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    """Создать декоратор, записывающий результат или ошибку вызова функции."""

    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        """Оборачивает функцию логированием."""

        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            """Запускает функцию и записывает результат или ошибку."""
            try:
                result = func(*args, **kwargs)
            except Exception as error:
                message = f"{func.__name__} error: {error}. " f"Inputs: {args}, {kwargs}"
                _write_log(message, filename)
                raise

            _write_log(f"{func.__name__} ok", filename)
            return result

        return wrapper

    return decorator


def _write_log(message: str, filename: str | None) -> None:
    """Записать сообщение в файл или вывести его в консоль."""
    if filename:
        with open(filename, "a", encoding="utf-8") as file:
            file.write(message + "\n")
    else:
        print(message)
