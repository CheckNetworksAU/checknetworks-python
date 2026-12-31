from typing import Literal

EndUserSafetyRecordRepresentativesItemDecisionType1 = Literal['changed', 'kept', 'removed']

END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_DECISION_TYPE_1_VALUES: set[EndUserSafetyRecordRepresentativesItemDecisionType1] = { 'changed', 'kept', 'removed',  }

def check_end_user_safety_record_representatives_item_decision_type_1(value: str) -> EndUserSafetyRecordRepresentativesItemDecisionType1:
    if value in END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_DECISION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_SAFETY_RECORD_REPRESENTATIVES_ITEM_DECISION_TYPE_1_VALUES!r}")
