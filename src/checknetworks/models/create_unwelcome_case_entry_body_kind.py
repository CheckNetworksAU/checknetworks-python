from typing import Literal

CreateUnwelcomeCaseEntryBodyKind = Literal['acknowledged', 'action', 'note', 'undertaking']

CREATE_UNWELCOME_CASE_ENTRY_BODY_KIND_VALUES: set[CreateUnwelcomeCaseEntryBodyKind] = { 'acknowledged', 'action', 'note', 'undertaking',  }

def check_create_unwelcome_case_entry_body_kind(value: str) -> CreateUnwelcomeCaseEntryBodyKind:
    if value in CREATE_UNWELCOME_CASE_ENTRY_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_UNWELCOME_CASE_ENTRY_BODY_KIND_VALUES!r}")
