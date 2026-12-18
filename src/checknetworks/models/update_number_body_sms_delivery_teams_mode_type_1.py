from typing import Literal

UpdateNumberBodySmsDeliveryTeamsModeType1 = Literal['shared', 'single']

UPDATE_NUMBER_BODY_SMS_DELIVERY_TEAMS_MODE_TYPE_1_VALUES: set[UpdateNumberBodySmsDeliveryTeamsModeType1] = { 'shared', 'single',  }

def check_update_number_body_sms_delivery_teams_mode_type_1(value: str) -> UpdateNumberBodySmsDeliveryTeamsModeType1:
    if value in UPDATE_NUMBER_BODY_SMS_DELIVERY_TEAMS_MODE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_NUMBER_BODY_SMS_DELIVERY_TEAMS_MODE_TYPE_1_VALUES!r}")
