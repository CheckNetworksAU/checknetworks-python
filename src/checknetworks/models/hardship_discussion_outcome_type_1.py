from typing import Literal

HardshipDiscussionOutcomeType1 = Literal['caseOpened', 'closed']

HARDSHIP_DISCUSSION_OUTCOME_TYPE_1_VALUES: set[HardshipDiscussionOutcomeType1] = { 'caseOpened', 'closed',  }

def check_hardship_discussion_outcome_type_1(value: str) -> HardshipDiscussionOutcomeType1:
    if value in HARDSHIP_DISCUSSION_OUTCOME_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_DISCUSSION_OUTCOME_TYPE_1_VALUES!r}")
