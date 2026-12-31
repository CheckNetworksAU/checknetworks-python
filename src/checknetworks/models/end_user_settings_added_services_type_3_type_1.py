from typing import Literal

EndUserSettingsAddedServicesType3Type1 = Literal['at_once', 'next_bill']

END_USER_SETTINGS_ADDED_SERVICES_TYPE_3_TYPE_1_VALUES: set[EndUserSettingsAddedServicesType3Type1] = { 'at_once', 'next_bill',  }

def check_end_user_settings_added_services_type_3_type_1(value: str) -> EndUserSettingsAddedServicesType3Type1:
    if value in END_USER_SETTINGS_ADDED_SERVICES_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SETTINGS_ADDED_SERVICES_TYPE_3_TYPE_1_VALUES!r}")
