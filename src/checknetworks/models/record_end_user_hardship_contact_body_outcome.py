from typing import Literal

RecordEndUserHardshipContactBodyOutcome = Literal['left_message', 'no_answer', 'reached', 'sent']

RECORD_END_USER_HARDSHIP_CONTACT_BODY_OUTCOME_VALUES: set[RecordEndUserHardshipContactBodyOutcome] = { 'left_message', 'no_answer', 'reached', 'sent',  }

def check_record_end_user_hardship_contact_body_outcome(value: str) -> RecordEndUserHardshipContactBodyOutcome:
    if value in RECORD_END_USER_HARDSHIP_CONTACT_BODY_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECORD_END_USER_HARDSHIP_CONTACT_BODY_OUTCOME_VALUES!r}")
