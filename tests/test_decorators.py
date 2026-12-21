import pytest

from src.decorators import log


@log()
def add(a: int, b: int) -> int:
    return a + b


@log()
def fail(x: int) -> None:
    raise ValueError("bad value")


def test_success_stdout(capsys: pytest.CaptureFixture[str]) -> None:
    assert add(2, 3) == 5
    assert capsys.readouterr().out == "add ok\n"


def test_error_stdout(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(ValueError):
        fail(42)
    out = capsys.readouterr().out
    assert "fail error: ValueError." in out
    assert "Inputs: (42,), {}" in out


def test_success_file(tmp_path: pytest.TempPathFactory) -> None:
    path = tmp_path / "log.txt"

    @log(str(path))
    def mul(a: int, b: int) -> int:
        return a * b

    assert mul(2, 4) == 8
    assert path.read_text(encoding="utf-8") == "mul ok\n"


def test_error_file(tmp_path: pytest.TempPathFactory) -> None:
    path = tmp_path / "log.txt"

    @log(str(path))
    def boom(a: int, b: int) -> None:
        raise KeyError("missing")

    with pytest.raises(KeyError):
        boom(1, b=2)
    content = path.read_text(encoding="utf-8")
    assert "boom error: KeyError." in content
    assert "Inputs: (1,), {'b': 2}" in content
