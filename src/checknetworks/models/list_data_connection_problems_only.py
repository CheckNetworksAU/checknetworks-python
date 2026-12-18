from typing import Literal

ListDataConnectionProblemsOnly = Literal['offline', 'unstable']

LIST_DATA_CONNECTION_PROBLEMS_ONLY_VALUES: set[ListDataConnectionProblemsOnly] = { 'offline', 'unstable',  }

def check_list_data_connection_problems_only(value: str) -> ListDataConnectionProblemsOnly:
    if value in LIST_DATA_CONNECTION_PROBLEMS_ONLY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_DATA_CONNECTION_PROBLEMS_ONLY_VALUES!r}")
