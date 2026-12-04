from typing import Literal

ListPsaPushesState = Literal['failed', 'pending', 'sent', 'skipped']

LIST_PSA_PUSHES_STATE_VALUES: set[ListPsaPushesState] = { 'failed', 'pending', 'sent', 'skipped',  }

def check_list_psa_pushes_state(value: str) -> ListPsaPushesState:
    if value in LIST_PSA_PUSHES_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PSA_PUSHES_STATE_VALUES!r}")
