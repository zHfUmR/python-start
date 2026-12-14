from hello_exercises import bmi, greet, rectangle_area, seconds_to_hms


def test_greet() -> None:
    assert greet("小明") == "你好，小明！"
    assert greet("") == "你好，！"


def test_rectangle_area() -> None:
    assert rectangle_area(3, 4) == 12
    assert rectangle_area(2.5, 2) == 5.0


def test_seconds_to_hms() -> None:
    assert seconds_to_hms(3661) == "1小时1分1秒"
    assert seconds_to_hms(59) == "0小时0分59秒"
    assert seconds_to_hms(0) == "0小时0分0秒"


def test_bmi() -> None:
    assert bmi(70, 1.75) == 22.9
