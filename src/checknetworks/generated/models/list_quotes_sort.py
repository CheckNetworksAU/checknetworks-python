from typing import Literal

ListQuotesSort = Literal['category', 'cost', 'expiry', 'poi', 'premises']

LIST_QUOTES_SORT_VALUES: set[ListQuotesSort] = { 'category', 'cost', 'expiry', 'poi', 'premises',  }

def check_list_quotes_sort(value: str) -> ListQuotesSort:
    if value in LIST_QUOTES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_QUOTES_SORT_VALUES!r}")
