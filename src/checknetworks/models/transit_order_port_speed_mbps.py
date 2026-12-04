from typing import Literal

TransitOrderPortSpeedMbps = Literal[10000, 25000, 100000]

TRANSIT_ORDER_PORT_SPEED_MBPS_VALUES: set[TransitOrderPortSpeedMbps] = { 10000, 25000, 100000,  }

def check_transit_order_port_speed_mbps(value: int) -> TransitOrderPortSpeedMbps:
    if value in TRANSIT_ORDER_PORT_SPEED_MBPS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_PORT_SPEED_MBPS_VALUES!r}")
