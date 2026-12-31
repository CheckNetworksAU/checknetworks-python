from typing import Literal

EndUserRepresentativeEndUserNoticeType3Type1 = Literal['failed', 'held', 'no_address', 'sent']

END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_3_TYPE_1_VALUES: set[EndUserRepresentativeEndUserNoticeType3Type1] = { 'failed', 'held', 'no_address', 'sent',  }

def check_end_user_representative_end_user_notice_type_3_type_1(value: str) -> EndUserRepresentativeEndUserNoticeType3Type1:
    if value in END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_3_TYPE_1_VALUES!r}")
