from typing import Literal

EndUserWithdrawnRecordWithdrawnVia = Literal['api', 'portal']

END_USER_WITHDRAWN_RECORD_WITHDRAWN_VIA_VALUES: set[EndUserWithdrawnRecordWithdrawnVia] = { 'api', 'portal',  }

def check_end_user_withdrawn_record_withdrawn_via(value: str) -> EndUserWithdrawnRecordWithdrawnVia:
    if value in END_USER_WITHDRAWN_RECORD_WITHDRAWN_VIA_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_WITHDRAWN_RECORD_WITHDRAWN_VIA_VALUES!r}")
