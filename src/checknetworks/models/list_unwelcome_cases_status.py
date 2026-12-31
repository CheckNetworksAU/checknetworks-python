from typing import Literal

ListUnwelcomeCasesStatus = Literal['closed', 'open']

LIST_UNWELCOME_CASES_STATUS_VALUES: set[ListUnwelcomeCasesStatus] = { 'closed', 'open',  }

def check_list_unwelcome_cases_status(value: str) -> ListUnwelcomeCasesStatus:
    if value in LIST_UNWELCOME_CASES_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_UNWELCOME_CASES_STATUS_VALUES!r}")
