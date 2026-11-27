from typing import Literal

DidNumberRoutingItemFailoverType0Trigger = Literal['afterSeconds', 'whenUnreachable']

DID_NUMBER_ROUTING_ITEM_FAILOVER_TYPE_0_TRIGGER_VALUES: set[DidNumberRoutingItemFailoverType0Trigger] = { 'afterSeconds', 'whenUnreachable',  }

def check_did_number_routing_item_failover_type_0_trigger(value: str) -> DidNumberRoutingItemFailoverType0Trigger:
    if value in DID_NUMBER_ROUTING_ITEM_FAILOVER_TYPE_0_TRIGGER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DID_NUMBER_ROUTING_ITEM_FAILOVER_TYPE_0_TRIGGER_VALUES!r}")
