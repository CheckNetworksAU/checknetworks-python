from typing import Literal

AddEndUserChargeBodyBillingType2Type1 = Literal['later', 'start']

ADD_END_USER_CHARGE_BODY_BILLING_TYPE_2_TYPE_1_VALUES: set[AddEndUserChargeBodyBillingType2Type1] = { 'later', 'start',  }

def check_add_end_user_charge_body_billing_type_2_type_1(value: str) -> AddEndUserChargeBodyBillingType2Type1:
    if value in ADD_END_USER_CHARGE_BODY_BILLING_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ADD_END_USER_CHARGE_BODY_BILLING_TYPE_2_TYPE_1_VALUES!r}")
