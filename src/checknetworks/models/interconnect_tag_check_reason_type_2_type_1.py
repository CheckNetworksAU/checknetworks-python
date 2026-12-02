from typing import Literal

InterconnectTagCheckReasonType2Type1 = Literal['inUse', 'outOfRange', 'reserved']

INTERCONNECT_TAG_CHECK_REASON_TYPE_2_TYPE_1_VALUES: set[InterconnectTagCheckReasonType2Type1] = { 'inUse', 'outOfRange', 'reserved',  }

def check_interconnect_tag_check_reason_type_2_type_1(value: str) -> InterconnectTagCheckReasonType2Type1:
    if value in INTERCONNECT_TAG_CHECK_REASON_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INTERCONNECT_TAG_CHECK_REASON_TYPE_2_TYPE_1_VALUES!r}")
