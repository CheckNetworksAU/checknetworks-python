from typing import Literal

ListCdrsDisposition = Literal['answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer']

LIST_CDRS_DISPOSITION_VALUES: set[ListCdrsDisposition] = { 'answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer',  }

def check_list_cdrs_disposition(value: str) -> ListCdrsDisposition:
    if value in LIST_CDRS_DISPOSITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_CDRS_DISPOSITION_VALUES!r}")
