from typing import Literal

CreateEndUserCreditNoticeBodyKind = Literal['disconnection', 'suspension']

CREATE_END_USER_CREDIT_NOTICE_BODY_KIND_VALUES: set[CreateEndUserCreditNoticeBodyKind] = { 'disconnection', 'suspension',  }

def check_create_end_user_credit_notice_body_kind(value: str) -> CreateEndUserCreditNoticeBodyKind:
    if value in CREATE_END_USER_CREDIT_NOTICE_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_CREDIT_NOTICE_BODY_KIND_VALUES!r}")
