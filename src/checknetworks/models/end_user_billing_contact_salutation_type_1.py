from typing import Literal

EndUserBillingContactSalutationType1 = Literal['Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx']

END_USER_BILLING_CONTACT_SALUTATION_TYPE_1_VALUES: set[EndUserBillingContactSalutationType1] = { 'Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx',  }

def check_end_user_billing_contact_salutation_type_1(value: str) -> EndUserBillingContactSalutationType1:
    if value in END_USER_BILLING_CONTACT_SALUTATION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_BILLING_CONTACT_SALUTATION_TYPE_1_VALUES!r}")
