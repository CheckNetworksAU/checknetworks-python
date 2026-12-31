from typing import Literal

EndUserCreditReviewOtherPersonContributed = Literal['no', 'not_known', 'yes']

END_USER_CREDIT_REVIEW_OTHER_PERSON_CONTRIBUTED_VALUES: set[EndUserCreditReviewOtherPersonContributed] = { 'no', 'not_known', 'yes',  }

def check_end_user_credit_review_other_person_contributed(value: str) -> EndUserCreditReviewOtherPersonContributed:
    if value in END_USER_CREDIT_REVIEW_OTHER_PERSON_CONTRIBUTED_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_REVIEW_OTHER_PERSON_CONTRIBUTED_VALUES!r}")
