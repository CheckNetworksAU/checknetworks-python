from typing import Literal

EndUserSafetyRecordInputAffectedPersonIsType2Type1 = Literal['customer', 'someone_else']

END_USER_SAFETY_RECORD_INPUT_AFFECTED_PERSON_IS_TYPE_2_TYPE_1_VALUES: set[EndUserSafetyRecordInputAffectedPersonIsType2Type1] = { 'customer', 'someone_else',  }

def check_end_user_safety_record_input_affected_person_is_type_2_type_1(value: str) -> EndUserSafetyRecordInputAffectedPersonIsType2Type1:
    if value in END_USER_SAFETY_RECORD_INPUT_AFFECTED_PERSON_IS_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_INPUT_AFFECTED_PERSON_IS_TYPE_2_TYPE_1_VALUES!r}")
