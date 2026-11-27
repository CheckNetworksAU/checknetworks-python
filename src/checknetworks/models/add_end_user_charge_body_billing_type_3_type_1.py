from typing import Literal

AddEndUserChargeBodyBillingType3Type1 = Literal['later', 'start']

ADD_END_USER_CHARGE_BODY_BILLING_TYPE_3_TYPE_1_VALUES: set[AddEndUserChargeBodyBillingType3Type1] = { 'later', 'start',  }

def check_add_end_user_charge_body_billing_type_3_type_1(value: str) -> AddEndUserChargeBodyBillingType3Type1:
    if value in ADD_END_USER_CHARGE_BODY_BILLING_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ADD_END_USER_CHARGE_BODY_BILLING_TYPE_3_TYPE_1_VALUES!r}")
