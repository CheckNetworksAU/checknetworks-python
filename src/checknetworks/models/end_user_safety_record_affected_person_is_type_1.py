from typing import Literal

EndUserSafetyRecordAffectedPersonIsType1 = Literal['customer', 'someone_else']

END_USER_SAFETY_RECORD_AFFECTED_PERSON_IS_TYPE_1_VALUES: set[EndUserSafetyRecordAffectedPersonIsType1] = { 'customer', 'someone_else',  }

def check_end_user_safety_record_affected_person_is_type_1(value: str) -> EndUserSafetyRecordAffectedPersonIsType1:
    if value in END_USER_SAFETY_RECORD_AFFECTED_PERSON_IS_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_AFFECTED_PERSON_IS_TYPE_1_VALUES!r}")
