from typing import Literal

EndUserDetailsSalutationType1 = Literal['Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx']

END_USER_DETAILS_SALUTATION_TYPE_1_VALUES: set[EndUserDetailsSalutationType1] = { 'Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx',  }

def check_end_user_details_salutation_type_1(value: str) -> EndUserDetailsSalutationType1:
    if value in END_USER_DETAILS_SALUTATION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_DETAILS_SALUTATION_TYPE_1_VALUES!r}")
