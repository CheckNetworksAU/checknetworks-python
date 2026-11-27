from typing import Literal

GetOutagesSort = Literal['-estimatedRestorationAt', '-firstPublishedAt', '-startedAt', 'estimatedRestorationAt', 'firstPublishedAt', 'startedAt']

GET_OUTAGES_SORT_VALUES: set[GetOutagesSort] = { '-estimatedRestorationAt', '-firstPublishedAt', '-startedAt', 'estimatedRestorationAt', 'firstPublishedAt', 'startedAt',  }

def check_get_outages_sort(value: str) -> GetOutagesSort:
    if value in GET_OUTAGES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_OUTAGES_SORT_VALUES!r}")
