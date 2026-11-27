from typing import Literal

OpticommRealizedEntryAction = Literal['ADD', 'DELETE', 'MODIFY', 'NO CHANGE']

OPTICOMM_REALIZED_ENTRY_ACTION_VALUES: set[OpticommRealizedEntryAction] = { 'ADD', 'DELETE', 'MODIFY', 'NO CHANGE',  }

def check_opticomm_realized_entry_action(value: str) -> OpticommRealizedEntryAction:
    if value in OPTICOMM_REALIZED_ENTRY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPTICOMM_REALIZED_ENTRY_ACTION_VALUES!r}")
