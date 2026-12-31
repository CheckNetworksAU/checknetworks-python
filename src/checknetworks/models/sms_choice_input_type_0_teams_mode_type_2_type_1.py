from typing import Literal

SmsChoiceInputType0TeamsModeType2Type1 = Literal['shared', 'single']

SMS_CHOICE_INPUT_TYPE_0_TEAMS_MODE_TYPE_2_TYPE_1_VALUES: set[SmsChoiceInputType0TeamsModeType2Type1] = { 'shared', 'single',  }

def check_sms_choice_input_type_0_teams_mode_type_2_type_1(value: str) -> SmsChoiceInputType0TeamsModeType2Type1:
    if value in SMS_CHOICE_INPUT_TYPE_0_TEAMS_MODE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SMS_CHOICE_INPUT_TYPE_0_TEAMS_MODE_TYPE_2_TYPE_1_VALUES!r}")
