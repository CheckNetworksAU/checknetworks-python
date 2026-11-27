from typing import Literal

CreateEndUserSafetyRecordBodyIdentifiedReason = Literal['domestic_family_violence', 'non_domestic_sexual_violence']

CREATE_END_USER_SAFETY_RECORD_BODY_IDENTIFIED_REASON_VALUES: set[CreateEndUserSafetyRecordBodyIdentifiedReason] = { 'domestic_family_violence', 'non_domestic_sexual_violence',  }

def check_create_end_user_safety_record_body_identified_reason(value: str) -> CreateEndUserSafetyRecordBodyIdentifiedReason:
    if value in CREATE_END_USER_SAFETY_RECORD_BODY_IDENTIFIED_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_END_USER_SAFETY_RECORD_BODY_IDENTIFIED_REASON_VALUES!r}")
