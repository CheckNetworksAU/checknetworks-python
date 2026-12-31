from typing import Literal

CreateUnwelcomeCaseBodyPattern = Literal['agreedRegular', 'regular', 'tenInADay', 'threeInFiveDays']

CREATE_UNWELCOME_CASE_BODY_PATTERN_VALUES: set[CreateUnwelcomeCaseBodyPattern] = { 'agreedRegular', 'regular', 'tenInADay', 'threeInFiveDays',  }

def check_create_unwelcome_case_body_pattern(value: str) -> CreateUnwelcomeCaseBodyPattern:
    if value in CREATE_UNWELCOME_CASE_BODY_PATTERN_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_UNWELCOME_CASE_BODY_PATTERN_VALUES!r}")
