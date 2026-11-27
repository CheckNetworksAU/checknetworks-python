from typing import Literal

PortOrderContactType0TypeType3Type1 = Literal['cr', 'sp']

PORT_ORDER_CONTACT_TYPE_0_TYPE_TYPE_3_TYPE_1_VALUES: set[PortOrderContactType0TypeType3Type1] = { 'cr', 'sp',  }

def check_port_order_contact_type_0_type_type_3_type_1(value: str) -> PortOrderContactType0TypeType3Type1:
    if value in PORT_ORDER_CONTACT_TYPE_0_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_CONTACT_TYPE_0_TYPE_TYPE_3_TYPE_1_VALUES!r}")
