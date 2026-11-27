from typing import Literal

CdrDispositionType1 = Literal['answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer']

CDR_DISPOSITION_TYPE_1_VALUES: set[CdrDispositionType1] = { 'answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer',  }

def check_cdr_disposition_type_1(value: str) -> CdrDispositionType1:
    if value in CDR_DISPOSITION_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_DISPOSITION_TYPE_1_VALUES!r}")
