from typing import Literal

EndUserDetailsNoDeliveryReasonType2Type1 = Literal['external', 'no_bill']

END_USER_DETAILS_NO_DELIVERY_REASON_TYPE_2_TYPE_1_VALUES: set[EndUserDetailsNoDeliveryReasonType2Type1] = { 'external', 'no_bill',  }

def check_end_user_details_no_delivery_reason_type_2_type_1(value: str) -> EndUserDetailsNoDeliveryReasonType2Type1:
    if value in END_USER_DETAILS_NO_DELIVERY_REASON_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_NO_DELIVERY_REASON_TYPE_2_TYPE_1_VALUES!r}")
