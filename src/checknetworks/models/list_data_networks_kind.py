from typing import Literal

ListDataNetworksKind = Literal['manySite', 'routed', 'twoSite']

LIST_DATA_NETWORKS_KIND_VALUES: set[ListDataNetworksKind] = { 'manySite', 'routed', 'twoSite',  }

def check_list_data_networks_kind(value: str) -> ListDataNetworksKind:
    if value in LIST_DATA_NETWORKS_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_DATA_NETWORKS_KIND_VALUES!r}")
