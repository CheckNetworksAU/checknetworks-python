from typing import Literal

HardshipNoticeProposedActionType3Type1 = Literal['disconnection', 'restriction', 'suspension']

HARDSHIP_NOTICE_PROPOSED_ACTION_TYPE_3_TYPE_1_VALUES: set[HardshipNoticeProposedActionType3Type1] = { 'disconnection', 'restriction', 'suspension',  }

def check_hardship_notice_proposed_action_type_3_type_1(value: str) -> HardshipNoticeProposedActionType3Type1:
    if value in HARDSHIP_NOTICE_PROPOSED_ACTION_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_NOTICE_PROPOSED_ACTION_TYPE_3_TYPE_1_VALUES!r}")
