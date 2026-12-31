from typing import Literal

EndUserCreditNoticeGivenBy = Literal['platform', 'you']

END_USER_CREDIT_NOTICE_GIVEN_BY_VALUES: set[EndUserCreditNoticeGivenBy] = { 'platform', 'you',  }

def check_end_user_credit_notice_given_by(value: str) -> EndUserCreditNoticeGivenBy:
    if value in END_USER_CREDIT_NOTICE_GIVEN_BY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_NOTICE_GIVEN_BY_VALUES!r}")
