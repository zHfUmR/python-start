from control_flow_exercises import collatz_steps, find_first, fizzbuzz, grade, sum_evens


def test_grade() -> None:
    assert grade(95) == "优秀"
    assert grade(90) == "优秀"
    assert grade(89) == "良好"
    assert grade(75) == "良好"
    assert grade(74) == "及格"
    assert grade(60) == "及格"
    assert grade(59) == "不及格"


def test_fizzbuzz() -> None:
    result = fizzbuzz(15)
    assert len(result) == 15
    assert result[0] == "1"
    assert result[2] == "Fizz"
    assert result[4] == "Buzz"
    assert result[14] == "FizzBuzz"
    assert fizzbuzz(0) == []


def test_sum_evens() -> None:
    assert sum_evens([1, 2, 3, 4, 6]) == 12
    assert sum_evens([]) == 0
    assert sum_evens([1, 3, 5]) == 0


def test_find_first() -> None:
    assert find_first(["a", "b", "c"], "b") == 1
    assert find_first(["a", "b", "c"], "z") == -1
    assert find_first(["a", "a"], "a") == 0


def test_collatz_steps() -> None:
    assert collatz_steps(1) == 0
    assert collatz_steps(6) == 8
    assert collatz_steps(7) == 16
