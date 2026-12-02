from typing import Literal

InterconnectTagCheckReasonType3Type1 = Literal['inUse', 'outOfRange', 'reserved']

INTERCONNECT_TAG_CHECK_REASON_TYPE_3_TYPE_1_VALUES: set[InterconnectTagCheckReasonType3Type1] = { 'inUse', 'outOfRange', 'reserved',  }

def check_interconnect_tag_check_reason_type_3_type_1(value: str) -> InterconnectTagCheckReasonType3Type1:
    if value in INTERCONNECT_TAG_CHECK_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INTERCONNECT_TAG_CHECK_REASON_TYPE_3_TYPE_1_VALUES!r}")
