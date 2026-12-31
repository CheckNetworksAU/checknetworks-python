from typing import Literal

HardshipContactOutcome = Literal['left_message', 'no_answer', 'reached', 'sent']

HARDSHIP_CONTACT_OUTCOME_VALUES: set[HardshipContactOutcome] = { 'left_message', 'no_answer', 'reached', 'sent',  }

def check_hardship_contact_outcome(value: str) -> HardshipContactOutcome:
    if value in HARDSHIP_CONTACT_OUTCOME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CONTACT_OUTCOME_VALUES!r}")
