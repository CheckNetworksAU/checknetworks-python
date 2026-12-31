from typing import Literal

EndUserSafetyRecordInputAffectedPersonIsType1 = Literal['customer', 'someone_else']

END_USER_SAFETY_RECORD_INPUT_AFFECTED_PERSON_IS_TYPE_1_VALUES: set[EndUserSafetyRecordInputAffectedPersonIsType1] = { 'customer', 'someone_else',  }

def check_end_user_safety_record_input_affected_person_is_type_1(value: str) -> EndUserSafetyRecordInputAffectedPersonIsType1:
    if value in END_USER_SAFETY_RECORD_INPUT_AFFECTED_PERSON_IS_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_INPUT_AFFECTED_PERSON_IS_TYPE_1_VALUES!r}")
