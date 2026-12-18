from typing import Literal

CreateDataNetworkBodyKind = Literal['manySite', 'routed', 'twoSite']

CREATE_DATA_NETWORK_BODY_KIND_VALUES: set[CreateDataNetworkBodyKind] = { 'manySite', 'routed', 'twoSite',  }

def check_create_data_network_body_kind(value: str) -> CreateDataNetworkBodyKind:
    if value in CREATE_DATA_NETWORK_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_DATA_NETWORK_BODY_KIND_VALUES!r}")
