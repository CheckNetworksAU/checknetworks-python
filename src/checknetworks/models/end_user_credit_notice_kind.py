from typing import Literal

EndUserCreditNoticeKind = Literal['disconnection', 'suspension']

END_USER_CREDIT_NOTICE_KIND_VALUES: set[EndUserCreditNoticeKind] = { 'disconnection', 'suspension',  }

def check_end_user_credit_notice_kind(value: str) -> EndUserCreditNoticeKind:
    if value in END_USER_CREDIT_NOTICE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_CREDIT_NOTICE_KIND_VALUES!r}")
