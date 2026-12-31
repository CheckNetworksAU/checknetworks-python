from typing import Literal

RecordEndUserHardshipContactBodyProposedActionType1 = Literal['disconnection', 'restriction', 'suspension']

RECORD_END_USER_HARDSHIP_CONTACT_BODY_PROPOSED_ACTION_TYPE_1_VALUES: set[RecordEndUserHardshipContactBodyProposedActionType1] = { 'disconnection', 'restriction', 'suspension',  }

def check_record_end_user_hardship_contact_body_proposed_action_type_1(value: str) -> RecordEndUserHardshipContactBodyProposedActionType1:
    if value in RECORD_END_USER_HARDSHIP_CONTACT_BODY_PROPOSED_ACTION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_HARDSHIP_CONTACT_BODY_PROPOSED_ACTION_TYPE_1_VALUES!r}")
