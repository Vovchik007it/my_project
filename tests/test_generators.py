from collections.abc import Iterator
from typing import Any

import pytest

from src.generators import card_number_generator, filter_by_currency, transaction_descriptions


@pytest.fixture
def transactions() -> list[dict[str, Any]]:
    return [
        {
            "operationAmount": {"currency": {"code": "USD"}},
            "description": "Оплата",
        },
        {
            "operationAmount": {"currency": {"code": "EUR"}},
            "description": "Перевод",
        },
        {"description": "Без валюты"},
    ]


@pytest.mark.parametrize(
    ("currency", "expected"),
    [("USD", ["Оплата"]), ("EUR", ["Перевод"]), ("GBP", [])],
)
def test_filter_by_currency(
    transactions: list[dict[str, Any]],
    currency: str,
    expected: list[str],
) -> None:
    result: Iterator[dict[str, Any]] = filter_by_currency(transactions, currency)
    assert [item.get("description", "") for item in result] == expected


def test_transaction_descriptions(
    transactions: list[dict[str, Any]],
) -> None:
    assert list(transaction_descriptions(transactions)) == [
        "Оплата",
        "Перевод",
        "Без валюты",
    ]


@pytest.mark.parametrize(
    ("start", "stop", "expected"),
    [
        (1, 2, ["0000 0000 0000 0001", "0000 0000 0000 0002"]),
        (1234567890123456, 1234567890123456, ["1234 5678 9012 3456"]),
    ],
)
def test_card_number_generator(
    start: int,
    stop: int,
    expected: list[str],
) -> None:
    assert list(card_number_generator(start, stop)) == expected


@pytest.mark.parametrize(
    ("start", "stop"),
    [(0, 1), (1, 10**16), (2, 1)],
)
def test_card_number_generator_rejects_invalid_range(
    start: int,
    stop: int,
) -> None:
    with pytest.raises(ValueError):
        list(card_number_generator(start, stop))
