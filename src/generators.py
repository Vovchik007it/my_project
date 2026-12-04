from collections.abc import Iterator
from typing import Any


def filter_by_currency(
    transactions: list[dict[str, Any]],
    currency: str,
) -> Iterator[dict[str, Any]]:
    """Последовательно возвращает транзакции в указанной валюте."""
    return (
        transaction
        for transaction in transactions
        if transaction.get("operationAmount", {}).get("currency", {}).get("code") == currency
    )


def transaction_descriptions(
    transactions: list[dict[str, Any]],
) -> Iterator[str]:
    """Последовательно возвращает описания транзакций."""
    for transaction in transactions:
        yield transaction.get("description", "")


def card_number_generator(start: int, stop: int) -> Iterator[str]:
    """Генерирует отформатированные номера карт в заданном диапазоне."""
    min_number = 1
    max_number = 10**16 - 1

    if not min_number <= start <= max_number:
        raise ValueError("start должен быть в диапазоне от 1 до 9999999999999999")
    if not min_number <= stop <= max_number:
        raise ValueError("stop должен быть в диапазоне от 1 до 9999999999999999")
    if start > stop:
        raise ValueError("start не должен быть больше stop")

    for number in range(start, stop + 1):
        digits = f"{number:016d}"
        yield " ".join(digits[index : index + 4] for index in range(0, 16, 4))
