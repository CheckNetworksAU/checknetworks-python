from typing import Literal

ResidentialLineVoicemailGreetingSourceType3Type1 = Literal['phone', 'upload']

RESIDENTIAL_LINE_VOICEMAIL_GREETING_SOURCE_TYPE_3_TYPE_1_VALUES: set[ResidentialLineVoicemailGreetingSourceType3Type1] = { 'phone', 'upload',  }

def check_residential_line_voicemail_greeting_source_type_3_type_1(value: str) -> ResidentialLineVoicemailGreetingSourceType3Type1:
    if value in RESIDENTIAL_LINE_VOICEMAIL_GREETING_SOURCE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_VOICEMAIL_GREETING_SOURCE_TYPE_3_TYPE_1_VALUES!r}")
