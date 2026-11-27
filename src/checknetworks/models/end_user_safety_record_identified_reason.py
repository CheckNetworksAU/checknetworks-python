from typing import Literal

EndUserSafetyRecordIdentifiedReason = Literal['domestic_family_violence', 'non_domestic_sexual_violence']

END_USER_SAFETY_RECORD_IDENTIFIED_REASON_VALUES: set[EndUserSafetyRecordIdentifiedReason] = { 'domestic_family_violence', 'non_domestic_sexual_violence',  }

def check_end_user_safety_record_identified_reason(value: str) -> EndUserSafetyRecordIdentifiedReason:
    if value in END_USER_SAFETY_RECORD_IDENTIFIED_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_IDENTIFIED_REASON_VALUES!r}")
