from typing import Literal

CreateEndUserRepresentativeBodyAuthoritiesType0Item = Literal['billing', 'complaints', 'dfv', 'full', 'hardship', 'scam', 'technical']

CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITIES_TYPE_0_ITEM_VALUES: set[CreateEndUserRepresentativeBodyAuthoritiesType0Item] = { 'billing', 'complaints', 'dfv', 'full', 'hardship', 'scam', 'technical',  }

def check_create_end_user_representative_body_authorities_type_0_item(value: str) -> CreateEndUserRepresentativeBodyAuthoritiesType0Item:
    if value in CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITIES_TYPE_0_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_REPRESENTATIVE_BODY_AUTHORITIES_TYPE_0_ITEM_VALUES!r}")
