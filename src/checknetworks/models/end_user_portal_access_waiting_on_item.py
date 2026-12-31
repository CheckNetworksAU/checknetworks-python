from typing import Literal

EndUserPortalAccessWaitingOnItem = Literal['complaintsProcess', 'dfvStatement', 'supportHours', 'supportPhone']

END_USER_PORTAL_ACCESS_WAITING_ON_ITEM_VALUES: set[EndUserPortalAccessWaitingOnItem] = { 'complaintsProcess', 'dfvStatement', 'supportHours', 'supportPhone',  }

def check_end_user_portal_access_waiting_on_item(value: str) -> EndUserPortalAccessWaitingOnItem:
    if value in END_USER_PORTAL_ACCESS_WAITING_ON_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_PORTAL_ACCESS_WAITING_ON_ITEM_VALUES!r}")
