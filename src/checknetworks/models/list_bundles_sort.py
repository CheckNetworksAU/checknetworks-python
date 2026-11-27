from typing import Literal

ListBundlesSort = Literal['-createdAt', '-updatedAt', 'createdAt', 'updatedAt']

LIST_BUNDLES_SORT_VALUES: set[ListBundlesSort] = { '-createdAt', '-updatedAt', 'createdAt', 'updatedAt',  }

def check_list_bundles_sort(value: str) -> ListBundlesSort:
    if value in LIST_BUNDLES_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_BUNDLES_SORT_VALUES!r}")
