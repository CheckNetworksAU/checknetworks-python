from typing import Literal

UpdateNumberBodySmsDeliveryTeamsModeType2Type1 = Literal['shared', 'single']

UPDATE_NUMBER_BODY_SMS_DELIVERY_TEAMS_MODE_TYPE_2_TYPE_1_VALUES: set[UpdateNumberBodySmsDeliveryTeamsModeType2Type1] = { 'shared', 'single',  }

def check_update_number_body_sms_delivery_teams_mode_type_2_type_1(value: str) -> UpdateNumberBodySmsDeliveryTeamsModeType2Type1:
    if value in UPDATE_NUMBER_BODY_SMS_DELIVERY_TEAMS_MODE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_NUMBER_BODY_SMS_DELIVERY_TEAMS_MODE_TYPE_2_TYPE_1_VALUES!r}")
