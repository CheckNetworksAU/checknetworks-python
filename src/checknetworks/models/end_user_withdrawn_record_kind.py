from typing import Literal

EndUserWithdrawnRecordKind = Literal['agreement', 'agreement_files', 'credit_assessment', 'deposit', 'guarantor']

END_USER_WITHDRAWN_RECORD_KIND_VALUES: set[EndUserWithdrawnRecordKind] = { 'agreement', 'agreement_files', 'credit_assessment', 'deposit', 'guarantor',  }

def check_end_user_withdrawn_record_kind(value: str) -> EndUserWithdrawnRecordKind:
    if value in END_USER_WITHDRAWN_RECORD_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_WITHDRAWN_RECORD_KIND_VALUES!r}")
