from typing import Literal

PortWaitingOnType2Type1 = Literal['gainingCarrier', 'losingCarrier', 'us', 'wholesaler']

PORT_WAITING_ON_TYPE_2_TYPE_1_VALUES: set[PortWaitingOnType2Type1] = { 'gainingCarrier', 'losingCarrier', 'us', 'wholesaler',  }

def check_port_waiting_on_type_2_type_1(value: str) -> PortWaitingOnType2Type1:
    if value in PORT_WAITING_ON_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PORT_WAITING_ON_TYPE_2_TYPE_1_VALUES!r}")
