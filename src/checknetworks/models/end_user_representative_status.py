from typing import Literal

EndUserRepresentativeStatus = Literal['active', 'revoked']

END_USER_REPRESENTATIVE_STATUS_VALUES: set[EndUserRepresentativeStatus] = { 'active', 'revoked',  }

def check_end_user_representative_status(value: str) -> EndUserRepresentativeStatus:
    if value in END_USER_REPRESENTATIVE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_REPRESENTATIVE_STATUS_VALUES!r}")
