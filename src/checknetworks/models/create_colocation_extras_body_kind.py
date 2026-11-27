from typing import Literal

CreateColocationExtrasBodyKind = Literal['bandwidth', 'cross_connect', 'network_port', 'power_outlet']

CREATE_COLOCATION_EXTRAS_BODY_KIND_VALUES: set[CreateColocationExtrasBodyKind] = { 'bandwidth', 'cross_connect', 'network_port', 'power_outlet',  }

def check_create_colocation_extras_body_kind(value: str) -> CreateColocationExtrasBodyKind:
    if value in CREATE_COLOCATION_EXTRAS_BODY_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_COLOCATION_EXTRAS_BODY_KIND_VALUES!r}")
