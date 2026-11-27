from typing import Literal

ListFaxPlanSendersSort = Literal['-createdAt', '-email', 'createdAt', 'email']

LIST_FAX_PLAN_SENDERS_SORT_VALUES: set[ListFaxPlanSendersSort] = { '-createdAt', '-email', 'createdAt', 'email',  }

def check_list_fax_plan_senders_sort(value: str) -> ListFaxPlanSendersSort:
    if value in LIST_FAX_PLAN_SENDERS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_FAX_PLAN_SENDERS_SORT_VALUES!r}")
