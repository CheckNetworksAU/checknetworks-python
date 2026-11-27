from typing import Literal

ListFaxPlansStatusItem = Literal['all', 'closed', 'open']

LIST_FAX_PLANS_STATUS_ITEM_VALUES: set[ListFaxPlansStatusItem] = { 'all', 'closed', 'open',  }

def check_list_fax_plans_status_item(value: str) -> ListFaxPlansStatusItem:
    if value in LIST_FAX_PLANS_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_FAX_PLANS_STATUS_ITEM_VALUES!r}")
