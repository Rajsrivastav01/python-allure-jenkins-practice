import allure
from calculator import add


@allure.epic("Calculator Application")
@allure.feature("Basic Operations")
@allure.story("Addition of two numbers")
def test_add_two_numbers():

    with allure.step("Given two numbers: 2 and 2"):
        a = 2
        b = 2

    with allure.step("When the addition function is executed"):
        actual_result = add(a, b)

    with allure.step("Then the result should be 4"):
        expected_result = 4

        allure.attach(
            f"Input: {a} + {b}\n"
            f"Expected: {expected_result}\n"
            f"Actual: {actual_result}",
            name="Calculation Details",
            attachment_type=allure.attachment_type.TEXT
        )

        assert actual_result == expected_result, (
            f"Expected {expected_result}, but got {actual_result}"
        )