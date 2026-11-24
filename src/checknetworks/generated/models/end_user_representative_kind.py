from typing import Literal

EndUserRepresentativeKind = Literal['advocate', 'authorised_representative', 'power_of_attorney']

END_USER_REPRESENTATIVE_KIND_VALUES: set[EndUserRepresentativeKind] = { 'advocate', 'authorised_representative', 'power_of_attorney',  }

def check_end_user_representative_kind(value: str) -> EndUserRepresentativeKind:
    if value in END_USER_REPRESENTATIVE_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_REPRESENTATIVE_KIND_VALUES!r}")
