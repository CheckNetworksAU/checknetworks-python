from typing import Literal

CreateEndUserRepresentativeBodyAuthoritiesItem = Literal['billing', 'complaints', 'dfv', 'full', 'hardship', 'technical']

CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITIES_ITEM_VALUES: set[CreateEndUserRepresentativeBodyAuthoritiesItem] = { 'billing', 'complaints', 'dfv', 'full', 'hardship', 'technical',  }

def check_create_end_user_representative_body_authorities_item(value: str) -> CreateEndUserRepresentativeBodyAuthoritiesItem:
    if value in CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITIES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITIES_ITEM_VALUES!r}")
