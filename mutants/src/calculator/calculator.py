"""
A simple calculator module with basic arithmetic operations.
"""

from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import (
    get_class_attribute as _mutmut_get_class_attribute,
)


class InvalidInputException(Exception):
    """Exception raised when input values are outside the valid range."""

    pass


mutants_xǁCalculatorǁvalidate_inputs__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCalculatorǁzero_value__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCalculatorǁadd__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCalculatorǁsubtract__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCalculatorǁmultiply__mutmut: MutantDict = {}  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut: MutantDict = {}  # type: ignore # mutmut generated


class Calculator:
    """Calculator class providing basic arithmetic operations."""

    LIMIT = 1_000_000

    @_mutmut_mutated(mutants_xǁCalculatorǁvalidate_inputs__mutmut)
    def validate_inputs(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_orig(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_1(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) and not (
            -self.LIMIT <= b <= self.LIMIT
        ):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_2(self, a, b):
        if (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_3(self, a, b):
        if not (+self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_4(self, a, b):
        if not (-self.LIMIT < a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_5(self, a, b):
        if not (-self.LIMIT <= a < self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_6(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_7(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (+self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_8(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT < b <= self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_9(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b < self.LIMIT):
            raise (InvalidInputException("Out of Range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_10(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException(None))

    def xǁCalculatorǁvalidate_inputs__mutmut_11(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("XXOut of RangeXX"))

    def xǁCalculatorǁvalidate_inputs__mutmut_12(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("out of range"))

    def xǁCalculatorǁvalidate_inputs__mutmut_13(self, a, b):
        if not (-self.LIMIT <= a <= self.LIMIT) or not (-self.LIMIT <= b <= self.LIMIT):
            raise (InvalidInputException("OUT OF RANGE"))

    @_mutmut_mutated(mutants_xǁCalculatorǁzero_value__mutmut)
    def zero_value(self, a, b):
        if b == 0:
            raise (ValueError("Cannot divide by zero"))

    def xǁCalculatorǁzero_value__mutmut_orig(self, a, b):
        if b == 0:
            raise (ValueError("Cannot divide by zero"))

    def xǁCalculatorǁzero_value__mutmut_1(self, a, b):
        if b != 0:
            raise (ValueError("Cannot divide by zero"))

    def xǁCalculatorǁzero_value__mutmut_2(self, a, b):
        if b == 1:
            raise (ValueError("Cannot divide by zero"))

    def xǁCalculatorǁzero_value__mutmut_3(self, a, b):
        if b == 0:
            raise (ValueError(None))

    def xǁCalculatorǁzero_value__mutmut_4(self, a, b):
        if b == 0:
            raise (ValueError("XXCannot divide by zeroXX"))

    def xǁCalculatorǁzero_value__mutmut_5(self, a, b):
        if b == 0:
            raise (ValueError("cannot divide by zero"))

    def xǁCalculatorǁzero_value__mutmut_6(self, a, b):
        if b == 0:
            raise (ValueError("CANNOT DIVIDE BY ZERO"))

    @_mutmut_mutated(mutants_xǁCalculatorǁadd__mutmut)
    def add(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a + b

    def xǁCalculatorǁadd__mutmut_orig(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a + b

    def xǁCalculatorǁadd__mutmut_1(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(None, b)
        return a + b

    def xǁCalculatorǁadd__mutmut_2(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, None)
        return a + b

    def xǁCalculatorǁadd__mutmut_3(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(b)
        return a + b

    def xǁCalculatorǁadd__mutmut_4(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(
            a,
        )
        return a + b

    def xǁCalculatorǁadd__mutmut_5(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a - b

    @_mutmut_mutated(mutants_xǁCalculatorǁsubtract__mutmut)
    def subtract(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a - b

    def xǁCalculatorǁsubtract__mutmut_orig(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a - b

    def xǁCalculatorǁsubtract__mutmut_1(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(None, b)
        return a - b

    def xǁCalculatorǁsubtract__mutmut_2(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, None)
        return a - b

    def xǁCalculatorǁsubtract__mutmut_3(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(b)
        return a - b

    def xǁCalculatorǁsubtract__mutmut_4(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(
            a,
        )
        return a - b

    def xǁCalculatorǁsubtract__mutmut_5(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a + b

    @_mutmut_mutated(mutants_xǁCalculatorǁmultiply__mutmut)
    def multiply(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a * b

    def xǁCalculatorǁmultiply__mutmut_orig(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a * b

    def xǁCalculatorǁmultiply__mutmut_1(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(None, b)
        return a * b

    def xǁCalculatorǁmultiply__mutmut_2(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, None)
        return a * b

    def xǁCalculatorǁmultiply__mutmut_3(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(b)
        return a * b

    def xǁCalculatorǁmultiply__mutmut_4(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(
            a,
        )
        return a * b

    def xǁCalculatorǁmultiply__mutmut_5(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self.validate_inputs(a, b)
        return a / b

    @_mutmut_mutated(mutants_xǁCalculatorǁdivide__mutmut)
    def divide(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, b)
        self.validate_inputs(a, b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_orig(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, b)
        self.validate_inputs(a, b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_1(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(None, b)
        self.validate_inputs(a, b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_2(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, None)
        self.validate_inputs(a, b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_3(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(b)
        self.validate_inputs(a, b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_4(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(
            a,
        )
        self.validate_inputs(a, b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_5(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, b)
        self.validate_inputs(None, b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_6(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, b)
        self.validate_inputs(a, None)
        return a / b

    def xǁCalculatorǁdivide__mutmut_7(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, b)
        self.validate_inputs(b)
        return a / b

    def xǁCalculatorǁdivide__mutmut_8(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, b)
        self.validate_inputs(
            a,
        )
        return a / b

    def xǁCalculatorǁdivide__mutmut_9(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self.zero_value(a, b)
        self.validate_inputs(a, b)
        return a * b


mutants_xǁCalculatorǁvalidate_inputs__mutmut["_mutmut_orig"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_orig")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_1"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_1")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_2"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_2")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_3"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_3")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_4"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_4")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_5"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_5")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_6"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_6")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_7"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_7")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_8"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_8")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_9"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_9")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_10"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_10")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_11"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_11")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_12"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_12")  # type: ignore # mutmut generated
mutants_xǁCalculatorǁvalidate_inputs__mutmut[
    "xǁCalculatorǁvalidate_inputs__mutmut_13"
] = _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁvalidate_inputs__mutmut_13")  # type: ignore # mutmut generated

mutants_xǁCalculatorǁzero_value__mutmut["_mutmut_orig"] = _mutmut_get_class_attribute(
    Calculator, "xǁCalculatorǁzero_value__mutmut_orig"
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁzero_value__mutmut["xǁCalculatorǁzero_value__mutmut_1"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁzero_value__mutmut_1")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁzero_value__mutmut["xǁCalculatorǁzero_value__mutmut_2"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁzero_value__mutmut_2")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁzero_value__mutmut["xǁCalculatorǁzero_value__mutmut_3"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁzero_value__mutmut_3")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁzero_value__mutmut["xǁCalculatorǁzero_value__mutmut_4"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁzero_value__mutmut_4")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁzero_value__mutmut["xǁCalculatorǁzero_value__mutmut_5"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁzero_value__mutmut_5")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁzero_value__mutmut["xǁCalculatorǁzero_value__mutmut_6"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁzero_value__mutmut_6")
)  # type: ignore # mutmut generated

mutants_xǁCalculatorǁadd__mutmut["_mutmut_orig"] = _mutmut_get_class_attribute(
    Calculator, "xǁCalculatorǁadd__mutmut_orig"
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁadd__mutmut["xǁCalculatorǁadd__mutmut_1"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁadd__mutmut_1")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁadd__mutmut["xǁCalculatorǁadd__mutmut_2"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁadd__mutmut_2")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁadd__mutmut["xǁCalculatorǁadd__mutmut_3"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁadd__mutmut_3")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁadd__mutmut["xǁCalculatorǁadd__mutmut_4"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁadd__mutmut_4")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁadd__mutmut["xǁCalculatorǁadd__mutmut_5"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁadd__mutmut_5")
)  # type: ignore # mutmut generated

mutants_xǁCalculatorǁsubtract__mutmut["_mutmut_orig"] = _mutmut_get_class_attribute(
    Calculator, "xǁCalculatorǁsubtract__mutmut_orig"
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁsubtract__mutmut["xǁCalculatorǁsubtract__mutmut_1"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁsubtract__mutmut_1")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁsubtract__mutmut["xǁCalculatorǁsubtract__mutmut_2"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁsubtract__mutmut_2")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁsubtract__mutmut["xǁCalculatorǁsubtract__mutmut_3"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁsubtract__mutmut_3")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁsubtract__mutmut["xǁCalculatorǁsubtract__mutmut_4"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁsubtract__mutmut_4")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁsubtract__mutmut["xǁCalculatorǁsubtract__mutmut_5"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁsubtract__mutmut_5")
)  # type: ignore # mutmut generated

mutants_xǁCalculatorǁmultiply__mutmut["_mutmut_orig"] = _mutmut_get_class_attribute(
    Calculator, "xǁCalculatorǁmultiply__mutmut_orig"
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁmultiply__mutmut["xǁCalculatorǁmultiply__mutmut_1"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁmultiply__mutmut_1")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁmultiply__mutmut["xǁCalculatorǁmultiply__mutmut_2"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁmultiply__mutmut_2")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁmultiply__mutmut["xǁCalculatorǁmultiply__mutmut_3"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁmultiply__mutmut_3")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁmultiply__mutmut["xǁCalculatorǁmultiply__mutmut_4"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁmultiply__mutmut_4")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁmultiply__mutmut["xǁCalculatorǁmultiply__mutmut_5"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁmultiply__mutmut_5")
)  # type: ignore # mutmut generated

mutants_xǁCalculatorǁdivide__mutmut["_mutmut_orig"] = _mutmut_get_class_attribute(
    Calculator, "xǁCalculatorǁdivide__mutmut_orig"
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_1"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_1")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_2"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_2")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_3"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_3")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_4"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_4")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_5"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_5")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_6"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_6")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_7"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_7")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_8"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_8")
)  # type: ignore # mutmut generated
mutants_xǁCalculatorǁdivide__mutmut["xǁCalculatorǁdivide__mutmut_9"] = (
    _mutmut_get_class_attribute(Calculator, "xǁCalculatorǁdivide__mutmut_9")
)  # type: ignore # mutmut generated
