from typing import Literal

HardshipContactProposedActionType1 = Literal['disconnection', 'restriction', 'suspension']

HARDSHIP_CONTACT_PROPOSED_ACTION_TYPE_1_VALUES: set[HardshipContactProposedActionType1] = { 'disconnection', 'restriction', 'suspension',  }

def check_hardship_contact_proposed_action_type_1(value: str) -> HardshipContactProposedActionType1:
    if value in HARDSHIP_CONTACT_PROPOSED_ACTION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HARDSHIP_CONTACT_PROPOSED_ACTION_TYPE_1_VALUES!r}")
