from typing import Literal

UnwelcomeCaseEntryKind = Literal['acknowledged', 'action', 'closed', 'complaint', 'escalation', 'letter', 'note', 'suspension', 'undertaking']

UNWELCOME_CASE_ENTRY_KIND_VALUES: set[UnwelcomeCaseEntryKind] = { 'acknowledged', 'action', 'closed', 'complaint', 'escalation', 'letter', 'note', 'suspension', 'undertaking',  }

def check_unwelcome_case_entry_kind(value: str) -> UnwelcomeCaseEntryKind:
    if value in UNWELCOME_CASE_ENTRY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UNWELCOME_CASE_ENTRY_KIND_VALUES!r}")
