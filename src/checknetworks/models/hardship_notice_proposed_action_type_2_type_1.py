from typing import Literal

HardshipNoticeProposedActionType2Type1 = Literal['disconnection', 'restriction', 'suspension']

HARDSHIP_NOTICE_PROPOSED_ACTION_TYPE_2_TYPE_1_VALUES: set[HardshipNoticeProposedActionType2Type1] = { 'disconnection', 'restriction', 'suspension',  }

def check_hardship_notice_proposed_action_type_2_type_1(value: str) -> HardshipNoticeProposedActionType2Type1:
    if value in HARDSHIP_NOTICE_PROPOSED_ACTION_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_NOTICE_PROPOSED_ACTION_TYPE_2_TYPE_1_VALUES!r}")
