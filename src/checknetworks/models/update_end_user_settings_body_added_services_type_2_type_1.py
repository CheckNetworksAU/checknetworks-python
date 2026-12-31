from typing import Literal

UpdateEndUserSettingsBodyAddedServicesType2Type1 = Literal['at_once', 'next_bill']

UPDATE_END_USER_SETTINGS_BODY_ADDED_SERVICES_TYPE_2_TYPE_1_VALUES: set[UpdateEndUserSettingsBodyAddedServicesType2Type1] = { 'at_once', 'next_bill',  }

def check_update_end_user_settings_body_added_services_type_2_type_1(value: str) -> UpdateEndUserSettingsBodyAddedServicesType2Type1:
    if value in UPDATE_END_USER_SETTINGS_BODY_ADDED_SERVICES_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_END_USER_SETTINGS_BODY_ADDED_SERVICES_TYPE_2_TYPE_1_VALUES!r}")
