from typing import Literal

SmsDeliveryTeamsModeType1 = Literal['shared', 'single']

SMS_DELIVERY_TEAMS_MODE_TYPE_1_VALUES: set[SmsDeliveryTeamsModeType1] = { 'shared', 'single',  }

def check_sms_delivery_teams_mode_type_1(value: str) -> SmsDeliveryTeamsModeType1:
    if value in SMS_DELIVERY_TEAMS_MODE_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_DELIVERY_TEAMS_MODE_TYPE_1_VALUES!r}")
