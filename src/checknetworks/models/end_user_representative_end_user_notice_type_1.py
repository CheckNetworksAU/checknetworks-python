from typing import Literal

EndUserRepresentativeEndUserNoticeType1 = Literal['failed', 'held', 'no_address', 'sent']

END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_1_VALUES: set[EndUserRepresentativeEndUserNoticeType1] = { 'failed', 'held', 'no_address', 'sent',  }

def check_end_user_representative_end_user_notice_type_1(value: str) -> EndUserRepresentativeEndUserNoticeType1:
    if value in END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_1_VALUES!r}")
