from typing import Literal

CreateEndUserRepresentativeBodyKind = Literal['advocate', 'authorised_representative', 'power_of_attorney']

CREATE_END_USER_REPRESENTATIVE_BODY_KIND_VALUES: set[CreateEndUserRepresentativeBodyKind] = { 'advocate', 'authorised_representative', 'power_of_attorney',  }

def check_create_end_user_representative_body_kind(value: str) -> CreateEndUserRepresentativeBodyKind:
    if value in CREATE_END_USER_REPRESENTATIVE_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_REPRESENTATIVE_BODY_KIND_VALUES!r}")
