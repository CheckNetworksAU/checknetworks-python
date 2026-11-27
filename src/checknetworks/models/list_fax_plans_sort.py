from typing import Literal

ListFaxPlansSort = Literal['-closedOn', '-createdAt', '-openedOn', 'closedOn', 'createdAt', 'openedOn']

LIST_FAX_PLANS_SORT_VALUES: set[ListFaxPlansSort] = { '-closedOn', '-createdAt', '-openedOn', 'closedOn', 'createdAt', 'openedOn',  }

def check_list_fax_plans_sort(value: str) -> ListFaxPlansSort:
    if value in LIST_FAX_PLANS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_FAX_PLANS_SORT_VALUES!r}")
