from typing import Literal

UpdateResidentialLineSettingsResponse200CallingPermissionsKeptItem = Literal['AUEmergency', 'AUFreecall']

UPDATE_RESIDENTIAL_LINE_SETTINGS_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES: set[UpdateResidentialLineSettingsResponse200CallingPermissionsKeptItem] = { 'AUEmergency', 'AUFreecall',  }

def check_update_residential_line_settings_response_200_calling_permissions_kept_item(value: str) -> UpdateResidentialLineSettingsResponse200CallingPermissionsKeptItem:
    if value in UPDATE_RESIDENTIAL_LINE_SETTINGS_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_RESIDENTIAL_LINE_SETTINGS_RESPONSE_200_CALLING_PERMISSIONS_KEPT_ITEM_VALUES!r}")
