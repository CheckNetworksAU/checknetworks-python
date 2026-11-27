from typing import Literal

Schema3UnidPortIdType3Type1 = Literal['1', '2', '3', '4']

SCHEMA_3_UNID_PORT_ID_TYPE_3_TYPE_1_VALUES: set[Schema3UnidPortIdType3Type1] = { '1', '2', '3', '4',  }

def check_schema_3_unid_port_id_type_3_type_1(value: str) -> Schema3UnidPortIdType3Type1:
    if value in SCHEMA_3_UNID_PORT_ID_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCHEMA_3_UNID_PORT_ID_TYPE_3_TYPE_1_VALUES!r}")
