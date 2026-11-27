from typing import Literal

Schema3FromPortId = Literal['1', '2', '3', '4']

SCHEMA_3_FROM_PORT_ID_VALUES: set[Schema3FromPortId] = { '1', '2', '3', '4',  }

def check_schema_3_from_port_id(value: str) -> Schema3FromPortId:
    if value in SCHEMA_3_FROM_PORT_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_3_FROM_PORT_ID_VALUES!r}")
