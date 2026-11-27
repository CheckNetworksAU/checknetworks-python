from typing import Literal

EndUserRepresentativeAuthoritiesItem = Literal['billing', 'complaints', 'dfv', 'full', 'hardship', 'technical']

END_USER_REPRESENTATIVE_AUTHORITIES_ITEM_VALUES: set[EndUserRepresentativeAuthoritiesItem] = { 'billing', 'complaints', 'dfv', 'full', 'hardship', 'technical',  }

def check_end_user_representative_authorities_item(value: str) -> EndUserRepresentativeAuthoritiesItem:
    if value in END_USER_REPRESENTATIVE_AUTHORITIES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_REPRESENTATIVE_AUTHORITIES_ITEM_VALUES!r}")
