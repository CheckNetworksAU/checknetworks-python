from typing import Literal

EndUserPortalAccessMissingContactsItem = Literal['supportHours', 'supportPhone']

END_USER_PORTAL_ACCESS_MISSING_CONTACTS_ITEM_VALUES: set[EndUserPortalAccessMissingContactsItem] = { 'supportHours', 'supportPhone',  }

def check_end_user_portal_access_missing_contacts_item(value: str) -> EndUserPortalAccessMissingContactsItem:
    if value in END_USER_PORTAL_ACCESS_MISSING_CONTACTS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_PORTAL_ACCESS_MISSING_CONTACTS_ITEM_VALUES!r}")
