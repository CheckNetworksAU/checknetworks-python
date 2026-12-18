from typing import Literal

ListDataNetworksState = Literal['active', 'all', 'removed']

LIST_DATA_NETWORKS_STATE_VALUES: set[ListDataNetworksState] = { 'active', 'all', 'removed',  }

def check_list_data_networks_state(value: str) -> ListDataNetworksState:
    if value in LIST_DATA_NETWORKS_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_DATA_NETWORKS_STATE_VALUES!r}")
