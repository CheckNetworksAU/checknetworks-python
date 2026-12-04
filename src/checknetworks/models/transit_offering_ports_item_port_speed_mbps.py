from typing import Literal

TransitOfferingPortsItemPortSpeedMbps = Literal[10000, 25000, 100000]

TRANSIT_OFFERING_PORTS_ITEM_PORT_SPEED_MBPS_VALUES: set[TransitOfferingPortsItemPortSpeedMbps] = { 10000, 25000, 100000,  }

def check_transit_offering_ports_item_port_speed_mbps(value: int) -> TransitOfferingPortsItemPortSpeedMbps:
    if value in TRANSIT_OFFERING_PORTS_ITEM_PORT_SPEED_MBPS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_OFFERING_PORTS_ITEM_PORT_SPEED_MBPS_VALUES!r}")
