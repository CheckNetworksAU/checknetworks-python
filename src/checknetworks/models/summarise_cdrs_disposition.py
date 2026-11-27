from typing import Literal

SummariseCdrsDisposition = Literal['answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer']

SUMMARISE_CDRS_DISPOSITION_VALUES: set[SummariseCdrsDisposition] = { 'answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer',  }

def check_summarise_cdrs_disposition(value: str) -> SummariseCdrsDisposition:
    if value in SUMMARISE_CDRS_DISPOSITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUMMARISE_CDRS_DISPOSITION_VALUES!r}")
