from typing import Literal

ListEnterpriseEthernetOrdersStatus = Literal['accepted', 'cancelled', 'complete', 'placed', 'rejected', 'submitted']

LIST_ENTERPRISE_ETHERNET_ORDERS_STATUS_VALUES: set[ListEnterpriseEthernetOrdersStatus] = { 'accepted', 'cancelled', 'complete', 'placed', 'rejected', 'submitted',  }

def check_list_enterprise_ethernet_orders_status(value: str) -> ListEnterpriseEthernetOrdersStatus:
    if value in LIST_ENTERPRISE_ETHERNET_ORDERS_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_ENTERPRISE_ETHERNET_ORDERS_STATUS_VALUES!r}")
