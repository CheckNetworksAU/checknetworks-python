from typing import Literal

TrunkInboundTargetTransport = Literal['tcp', 'tls', 'udp']

TRUNK_INBOUND_TARGET_TRANSPORT_VALUES: set[TrunkInboundTargetTransport] = { 'tcp', 'tls', 'udp',  }

def check_trunk_inbound_target_transport(value: str) -> TrunkInboundTargetTransport:
    if value in TRUNK_INBOUND_TARGET_TRANSPORT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRUNK_INBOUND_TARGET_TRANSPORT_VALUES!r}")
