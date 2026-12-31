from typing import Literal

HardshipReviewMethod = Literal['email', 'in_person', 'phone', 'portal', 'post', 'sms']

HARDSHIP_REVIEW_METHOD_VALUES: set[HardshipReviewMethod] = { 'email', 'in_person', 'phone', 'portal', 'post', 'sms',  }

def check_hardship_review_method(value: str) -> HardshipReviewMethod:
    if value in HARDSHIP_REVIEW_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_REVIEW_METHOD_VALUES!r}")
