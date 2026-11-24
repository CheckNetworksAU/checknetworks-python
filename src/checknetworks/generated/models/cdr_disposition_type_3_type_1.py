from typing import Literal

CdrDispositionType3Type1 = Literal['answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer']

CDR_DISPOSITION_TYPE_3_TYPE_1_VALUES: set[CdrDispositionType3Type1] = { 'answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer',  }

def check_cdr_disposition_type_3_type_1(value: str) -> CdrDispositionType3Type1:
    if value in CDR_DISPOSITION_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_DISPOSITION_TYPE_3_TYPE_1_VALUES!r}")
