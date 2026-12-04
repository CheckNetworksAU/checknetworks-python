from typing import Literal

CreateTransitOrderBodyPortSpeedMbps = Literal[10000, 25000, 100000]

CREATE_TRANSIT_ORDER_BODY_PORT_SPEED_MBPS_VALUES: set[CreateTransitOrderBodyPortSpeedMbps] = { 10000, 25000, 100000,  }

def check_create_transit_order_body_port_speed_mbps(value: int) -> CreateTransitOrderBodyPortSpeedMbps:
    if value in CREATE_TRANSIT_ORDER_BODY_PORT_SPEED_MBPS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_TRANSIT_ORDER_BODY_PORT_SPEED_MBPS_VALUES!r}")
