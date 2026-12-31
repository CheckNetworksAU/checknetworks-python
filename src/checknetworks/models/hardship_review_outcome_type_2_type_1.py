from typing import Literal

HardshipReviewOutcomeType2Type1 = Literal['ended', 'kept', 'varied']

HARDSHIP_REVIEW_OUTCOME_TYPE_2_TYPE_1_VALUES: set[HardshipReviewOutcomeType2Type1] = { 'ended', 'kept', 'varied',  }

def check_hardship_review_outcome_type_2_type_1(value: str) -> HardshipReviewOutcomeType2Type1:
    if value in HARDSHIP_REVIEW_OUTCOME_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_REVIEW_OUTCOME_TYPE_2_TYPE_1_VALUES!r}")
