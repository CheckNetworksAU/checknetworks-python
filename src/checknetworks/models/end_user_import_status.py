from typing import Literal

EndUserImportStatus = Literal['failed', 'finished', 'processing']

END_USER_IMPORT_STATUS_VALUES: set[EndUserImportStatus] = { 'failed', 'finished', 'processing',  }

def check_end_user_import_status(value: str) -> EndUserImportStatus:
    if value in END_USER_IMPORT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {END_USER_IMPORT_STATUS_VALUES!r}")
