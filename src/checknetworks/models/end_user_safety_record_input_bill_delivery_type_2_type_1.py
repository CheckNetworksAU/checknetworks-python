from typing import Literal

EndUserSafetyRecordInputBillDeliveryType2Type1 = Literal['none', 'portal_only', 'safe_email', 'safe_post']

END_USER_SAFETY_RECORD_INPUT_BILL_DELIVERY_TYPE_2_TYPE_1_VALUES: set[EndUserSafetyRecordInputBillDeliveryType2Type1] = { 'none', 'portal_only', 'safe_email', 'safe_post',  }

def check_end_user_safety_record_input_bill_delivery_type_2_type_1(value: str) -> EndUserSafetyRecordInputBillDeliveryType2Type1:
    if value in END_USER_SAFETY_RECORD_INPUT_BILL_DELIVERY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_INPUT_BILL_DELIVERY_TYPE_2_TYPE_1_VALUES!r}")
