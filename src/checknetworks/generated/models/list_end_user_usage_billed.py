from typing import Literal

ListEndUserUsageBilled = Literal['false', 'true']

LIST_END_USER_USAGE_BILLED_VALUES: set[ListEndUserUsageBilled] = { 'false', 'true',  }

def check_list_end_user_usage_billed(value: str) -> ListEndUserUsageBilled:
    if value in LIST_END_USER_USAGE_BILLED_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_END_USER_USAGE_BILLED_VALUES!r}")
