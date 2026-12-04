from typing import Literal

ListDegradationsSort = Literal['-startedAt', '-updatedAt', 'startedAt', 'updatedAt']

LIST_DEGRADATIONS_SORT_VALUES: set[ListDegradationsSort] = { '-startedAt', '-updatedAt', 'startedAt', 'updatedAt',  }

def check_list_degradations_sort(value: str) -> ListDegradationsSort:
    if value in LIST_DEGRADATIONS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_DEGRADATIONS_SORT_VALUES!r}")
