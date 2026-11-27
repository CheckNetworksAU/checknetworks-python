from typing import Literal

UpdateTrunkResponse200CallingPermissionsKeptItem = Literal['AUEmergency', 'AUFreecall']

UPDATE_TRUNK_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES: set[UpdateTrunkResponse200CallingPermissionsKeptItem] = { 'AUEmergency', 'AUFreecall',  }

def check_update_trunk_response_200_calling_permissions_kept_item(value: str) -> UpdateTrunkResponse200CallingPermissionsKeptItem:
    if value in UPDATE_TRUNK_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_TRUNK_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES!r}")
