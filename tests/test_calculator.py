
import allure
import pytest
from calculator import add


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 2, 4),       # FAIL: expected 4, actual 0
        (5, 3, 2),       # PASS: expected 2, actual 2
        (10, 0, 10),     # FAIL: expected 10, actual 10? No, actual 10? 
        (-2, -3, -5),    # FAIL: expected -5, actual 1
        (7, 7, 0),       # PASS: expected 0, actual 0
        (0, 5, -5)       # PASS: expected -5, actual -5
    ]
)
@allure.epic("Calculator Application")
@allure.feature("Basic Operations")
@allure.story("Addition of two numbers")
def test_add_two_numbers(a, b, expected):

    with allure.step(f"Given two numbers: {a} and {b}"):

        allure.attach(
            f"First number: {a}\nSecond number: {b}",
            name="Input Details",
            attachment_type=allure.attachment_type.TEXT
        )

    with allure.step("When the addition function is executed"):

        actual_result = add(a, b)

    with allure.step("Then the result should match the expected value"):

        allure.attach(
            f"Input: {a} + {b}\n"
            f"Expected: {expected}\n"
            f"Actual: {actual_result}",
            name="Calculation Details",
            attachment_type=allure.attachment_type.TEXT
        )

        assert actual_result == expected, (
            f"Expected {expected}, but got {actual_result}"
        )
