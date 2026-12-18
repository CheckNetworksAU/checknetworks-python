from typing import Literal

SmsDeliveryInputTeamsModeType2Type1 = Literal['shared', 'single']

SMS_DELIVERY_INPUT_TEAMS_MODE_TYPE_2_TYPE_1_VALUES: set[SmsDeliveryInputTeamsModeType2Type1] = { 'shared', 'single',  }

def check_sms_delivery_input_teams_mode_type_2_type_1(value: str) -> SmsDeliveryInputTeamsModeType2Type1:
    if value in SMS_DELIVERY_INPUT_TEAMS_MODE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_DELIVERY_INPUT_TEAMS_MODE_TYPE_2_TYPE_1_VALUES!r}")
