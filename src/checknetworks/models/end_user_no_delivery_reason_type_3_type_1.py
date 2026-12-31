from typing import Literal

EndUserNoDeliveryReasonType3Type1 = Literal['external', 'no_bill']

END_USER_NO_DELIVERY_REASON_TYPE_3_TYPE_1_VALUES: set[EndUserNoDeliveryReasonType3Type1] = { 'external', 'no_bill',  }

def check_end_user_no_delivery_reason_type_3_type_1(value: str) -> EndUserNoDeliveryReasonType3Type1:
    if value in END_USER_NO_DELIVERY_REASON_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_NO_DELIVERY_REASON_TYPE_3_TYPE_1_VALUES!r}")
