from typing import Literal

EndUserDetailsAltContactSalutationType2Type1 = Literal['Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx']

END_USER_DETAILS_ALT_CONTACT_SALUTATION_TYPE_2_TYPE_1_VALUES: set[EndUserDetailsAltContactSalutationType2Type1] = { 'Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx',  }

def check_end_user_details_alt_contact_salutation_type_2_type_1(value: str) -> EndUserDetailsAltContactSalutationType2Type1:
    if value in END_USER_DETAILS_ALT_CONTACT_SALUTATION_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_ALT_CONTACT_SALUTATION_TYPE_2_TYPE_1_VALUES!r}")
