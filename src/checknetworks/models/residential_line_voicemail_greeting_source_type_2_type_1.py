from typing import Literal

ResidentialLineVoicemailGreetingSourceType2Type1 = Literal['phone', 'upload']

RESIDENTIAL_LINE_VOICEMAIL_GREETING_SOURCE_TYPE_2_TYPE_1_VALUES: set[ResidentialLineVoicemailGreetingSourceType2Type1] = { 'phone', 'upload',  }

def check_residential_line_voicemail_greeting_source_type_2_type_1(value: str) -> ResidentialLineVoicemailGreetingSourceType2Type1:
    if value in RESIDENTIAL_LINE_VOICEMAIL_GREETING_SOURCE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RESIDENTIAL_LINE_VOICEMAIL_GREETING_SOURCE_TYPE_2_TYPE_1_VALUES!r}")
