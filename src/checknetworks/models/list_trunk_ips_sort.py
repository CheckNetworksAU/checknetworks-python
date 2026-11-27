from typing import Literal

ListTrunkIpsSort = Literal['-createdAt', '-ipAddress', 'createdAt', 'ipAddress']

LIST_TRUNK_IPS_SORT_VALUES: set[ListTrunkIpsSort] = { '-createdAt', '-ipAddress', 'createdAt', 'ipAddress',  }

def check_list_trunk_ips_sort(value: str) -> ListTrunkIpsSort:
    if value in LIST_TRUNK_IPS_SORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_TRUNK_IPS_SORT_VALUES!r}")
