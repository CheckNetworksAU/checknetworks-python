from typing import Literal

UnwelcomeCasePatternType2Type1 = Literal['agreedRegular', 'regular', 'tenInADay', 'threeInFiveDays']

UNWELCOME_CASE_PATTERN_TYPE_2_TYPE_1_VALUES: set[UnwelcomeCasePatternType2Type1] = { 'agreedRegular', 'regular', 'tenInADay', 'threeInFiveDays',  }

def check_unwelcome_case_pattern_type_2_type_1(value: str) -> UnwelcomeCasePatternType2Type1:
    if value in UNWELCOME_CASE_PATTERN_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UNWELCOME_CASE_PATTERN_TYPE_2_TYPE_1_VALUES!r}")
