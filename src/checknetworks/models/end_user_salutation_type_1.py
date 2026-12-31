from typing import Literal

EndUserSalutationType1 = Literal['Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx']

END_USER_SALUTATION_TYPE_1_VALUES: set[EndUserSalutationType1] = { 'Dr', 'Miss', 'Mr', 'Mrs', 'Ms', 'Mx',  }

def check_end_user_salutation_type_1(value: str) -> EndUserSalutationType1:
    if value in END_USER_SALUTATION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SALUTATION_TYPE_1_VALUES!r}")
