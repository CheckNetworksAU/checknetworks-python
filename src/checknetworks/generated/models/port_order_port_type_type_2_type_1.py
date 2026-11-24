from typing import Literal

PortOrderPortTypeType2Type1 = Literal['CatA', 'CatC', 'Inbound', 'Mob']

PORT_ORDER_PORT_TYPE_TYPE_2_TYPE_1_VALUES: set[PortOrderPortTypeType2Type1] = { 'CatA', 'CatC', 'Inbound', 'Mob',  }

def check_port_order_port_type_type_2_type_1(value: str) -> PortOrderPortTypeType2Type1:
    if value in PORT_ORDER_PORT_TYPE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_ORDER_PORT_TYPE_TYPE_2_TYPE_1_VALUES!r}")
