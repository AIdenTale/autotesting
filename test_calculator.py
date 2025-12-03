from main import Calculator

def get_calculator():
    calculator = Calculator()
    return calculator

class CalculatorCollection:
        def __init__(self, x, y, result, is_error):
            self.x = x
            self.y = y
            self.result = result
            self.is_error = is_error

def test_calculator_add():
    calculator = get_calculator()

    cases = [
        CalculatorCollection(
            1,
            1,
            2,
            False
        ),
        CalculatorCollection(
            5,
            7,
            12,
            False
        ),
        CalculatorCollection(
            136,
            124,
            260,
            False
        ),
        CalculatorCollection(
            5,
            5,
            10,
            False
        ),
        CalculatorCollection(
            7,
            7,
            2,
            True
        ),
    ]

    for case in cases:
        try:
            result = calculator.add(case.x, case.y)
            if result != case.result:
                raise Exception(f"{result} != {case.result} x: {case.x}, y: {case.y}")
        except Exception as e:
            if not case.is_error:
                raise e



def test_calculator_divide():
    calculator = get_calculator()

    cases = [
        CalculatorCollection(
            1,
            1,
            1,
            False
        ),
        CalculatorCollection(
            50,
            10,
            5,
            False
        ),
        CalculatorCollection(
            250,
            5,
            50,
            False
        ),
        CalculatorCollection(
            124,
            5,
            24.8,
            False
        ),
        CalculatorCollection(
            7,
            7,
            2,
            True
        ),
        CalculatorCollection(
            7,
            0,
            0,
            True
        ),
    ]

    for case in cases:
        try:
            result = calculator.divide(case.x, case.y)
            if result != case.result:
                raise Exception(f"{result} != {case.result} x: {case.x}, y: {case.y}")
        except Exception as e:
            if not case.is_error:
                raise e

def test_calculator_is_prime():
    calculator = get_calculator()

    cases = [
        CalculatorCollection(
            1,
            0,
            False,
            False
        ),
        CalculatorCollection(
            50,
            0,
            True,
            False
        ),
        CalculatorCollection(
            400,
            0,
            True,
            False
        ),
        CalculatorCollection(
            401,
            0,
            False,
            False
        ),
        CalculatorCollection(
            0,
            0,
            True,
            False
        ),
        CalculatorCollection(
            -1,
            0,
            False,
            False
        ),
    ]

    for case in cases:
        try:
            result = calculator.is_prime(case.x)
            if result != case.result:
                raise Exception(f"{result} != {case.result} x: {case.x}")
        except Exception as e:
            if not case.is_error:
                raise e