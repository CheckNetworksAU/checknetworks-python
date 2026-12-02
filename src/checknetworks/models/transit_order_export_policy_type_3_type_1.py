from typing import Literal

TransitOrderExportPolicyType3Type1 = Literal['default', 'full', 'partial']

TRANSIT_ORDER_EXPORT_POLICY_TYPE_3_TYPE_1_VALUES: set[TransitOrderExportPolicyType3Type1] = { 'default', 'full', 'partial',  }

def check_transit_order_export_policy_type_3_type_1(value: str) -> TransitOrderExportPolicyType3Type1:
    if value in TRANSIT_ORDER_EXPORT_POLICY_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_EXPORT_POLICY_TYPE_3_TYPE_1_VALUES!r}")
