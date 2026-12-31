from typing import Literal

HardshipNoticeGivenMethodType3Type1 = Literal['email', 'in_person', 'post']

HARDSHIP_NOTICE_GIVEN_METHOD_TYPE_3_TYPE_1_VALUES: set[HardshipNoticeGivenMethodType3Type1] = { 'email', 'in_person', 'post',  }

def check_hardship_notice_given_method_type_3_type_1(value: str) -> HardshipNoticeGivenMethodType3Type1:
    if value in HARDSHIP_NOTICE_GIVEN_METHOD_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_NOTICE_GIVEN_METHOD_TYPE_3_TYPE_1_VALUES!r}")
