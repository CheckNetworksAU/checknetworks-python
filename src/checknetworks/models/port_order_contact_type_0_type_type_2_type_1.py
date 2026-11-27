from typing import Literal

PortOrderContactType0TypeType2Type1 = Literal['cr', 'sp']

PORT_ORDER_CONTACT_TYPE_0_TYPE_TYPE_2_TYPE_1_VALUES: set[PortOrderContactType0TypeType2Type1] = { 'cr', 'sp',  }

def check_port_order_contact_type_0_type_type_2_type_1(value: str) -> PortOrderContactType0TypeType2Type1:
    if value in PORT_ORDER_CONTACT_TYPE_0_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_CONTACT_TYPE_0_TYPE_TYPE_2_TYPE_1_VALUES!r}")
