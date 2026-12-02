from typing import Literal

InterconnectTagCheckReasonType1 = Literal['inUse', 'outOfRange', 'reserved']

INTERCONNECT_TAG_CHECK_REASON_TYPE_1_VALUES: set[InterconnectTagCheckReasonType1] = { 'inUse', 'outOfRange', 'reserved',  }

def check_interconnect_tag_check_reason_type_1(value: str) -> InterconnectTagCheckReasonType1:
    if value in INTERCONNECT_TAG_CHECK_REASON_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INTERCONNECT_TAG_CHECK_REASON_TYPE_1_VALUES!r}")
