from typing import Literal

EndUserRepresentativeEndUserNoticeType2Type1 = Literal['failed', 'held', 'no_address', 'sent']

END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_2_TYPE_1_VALUES: set[EndUserRepresentativeEndUserNoticeType2Type1] = { 'failed', 'held', 'no_address', 'sent',  }

def check_end_user_representative_end_user_notice_type_2_type_1(value: str) -> EndUserRepresentativeEndUserNoticeType2Type1:
    if value in END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_REPRESENTATIVE_END_USER_NOTICE_TYPE_2_TYPE_1_VALUES!r}")
