from typing import Literal

ObjectToPortOutBodyCode = Literal['001', '003', '004', '005']

OBJECT_TO_PORT_OUT_BODY_CODE_VALUES: set[ObjectToPortOutBodyCode] = { '001', '003', '004', '005',  }

def check_object_to_port_out_body_code(value: str) -> ObjectToPortOutBodyCode:
    if value in OBJECT_TO_PORT_OUT_BODY_CODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OBJECT_TO_PORT_OUT_BODY_CODE_VALUES!r}")
