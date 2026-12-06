from pathlib import Path

from _pytest.capture import CaptureFixture

from src.decorators import log


def test_success_to_console(capsys: CaptureFixture[str]) -> None:
    """Проверить логирование успешного вызова в консоль."""

    @log()
    def add(x: int, y: int) -> int:
        """Сложить два числа."""
        return x + y

    assert add(1, 2) == 3
    assert capsys.readouterr().out == "add ok\n"


def test_success_to_file(tmp_path: Path) -> None:
    """Проверить логирование успешного вызова в файл."""
    filename = tmp_path / "mylog.txt"

    @log(filename=str(filename))
    def greet() -> str:
        """Вернуть приветствие."""
        return "hello"

    assert greet() == "hello"
    assert filename.read_text(encoding="utf-8") == "greet ok\n"


def test_error_to_console(capsys: CaptureFixture[str]) -> None:
    """Проверить, что ошибка логируется и повторно выбрасывается."""

    @log()
    def fail(value: int) -> None:
        """Вызвать ошибку."""
        raise ValueError("bad value")

    try:
        fail(5)
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалась ошибка ValueError")

    output = capsys.readouterr().out
    assert "fail error: bad value" in output
    assert "Inputs: (5,), {}" in output


def test_error_to_file(tmp_path: Path) -> None:
    """Проверить логирование ошибки в файл."""
    filename = tmp_path / "errors.txt"

    @log(filename=str(filename))
    def fail() -> None:
        """Вызвать ошибку."""
        raise RuntimeError("failure")

    try:
        fail()
    except RuntimeError:
        pass
    else:
        raise AssertionError("Ожидалась ошибка RuntimeError")

    output = filename.read_text(encoding="utf-8")
    assert "fail error: failure" in output
    assert "Inputs: (), {}" in output
