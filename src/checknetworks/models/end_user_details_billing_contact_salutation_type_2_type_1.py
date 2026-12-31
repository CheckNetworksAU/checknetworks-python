from typing import Literal

EndUserDetailsBillingContactSalutationType2Type1 = Literal['Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx']

END_USER_DETAILS_BILLING_CONTACT_SALUTATION_TYPE_2_TYPE_1_VALUES: set[EndUserDetailsBillingContactSalutationType2Type1] = { 'Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx',  }

def check_end_user_details_billing_contact_salutation_type_2_type_1(value: str) -> EndUserDetailsBillingContactSalutationType2Type1:
    if value in END_USER_DETAILS_BILLING_CONTACT_SALUTATION_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_BILLING_CONTACT_SALUTATION_TYPE_2_TYPE_1_VALUES!r}")
