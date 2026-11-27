from typing import Literal

CdrDispositionType2Type1 = Literal['answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer']

CDR_DISPOSITION_TYPE_2_TYPE_1_VALUES: set[CdrDispositionType2Type1] = { 'answered', 'blocked', 'busy', 'cancelled', 'failed', 'in_progress', 'no_answer',  }

def check_cdr_disposition_type_2_type_1(value: str) -> CdrDispositionType2Type1:
    if value in CDR_DISPOSITION_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CDR_DISPOSITION_TYPE_2_TYPE_1_VALUES!r}")
