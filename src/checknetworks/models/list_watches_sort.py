from typing import Literal

ListWatchesSort = Literal['-createdAt', '-lastNotifiedAt', '-reference', 'createdAt', 'lastNotifiedAt', 'reference']

LIST_WATCHES_SORT_VALUES: set[ListWatchesSort] = { '-createdAt', '-lastNotifiedAt', '-reference', 'createdAt', 'lastNotifiedAt', 'reference',  }

def check_list_watches_sort(value: str) -> ListWatchesSort:
    if value in LIST_WATCHES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_WATCHES_SORT_VALUES!r}")
