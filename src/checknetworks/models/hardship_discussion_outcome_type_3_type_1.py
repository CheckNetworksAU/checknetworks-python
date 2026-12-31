from typing import Literal

HardshipDiscussionOutcomeType3Type1 = Literal['caseOpened', 'closed']

HARDSHIP_DISCUSSION_OUTCOME_TYPE_3_TYPE_1_VALUES: set[HardshipDiscussionOutcomeType3Type1] = { 'caseOpened', 'closed',  }

def check_hardship_discussion_outcome_type_3_type_1(value: str) -> HardshipDiscussionOutcomeType3Type1:
    if value in HARDSHIP_DISCUSSION_OUTCOME_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_DISCUSSION_OUTCOME_TYPE_3_TYPE_1_VALUES!r}")
