import pytest
from fuel import convert, gauge

def test_convert():
    assert convert("1/4") == 25

def test_value():
    with pytest.raises(ValueError):
        convert("cat/dog")
        convert("2/1")

def test_zero():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")

def test_gauge():
    assert gauge(0.5) == "E"
    assert gauge(99.5) == "F"
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(50) == "50%"
