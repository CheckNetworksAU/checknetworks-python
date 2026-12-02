from typing import Literal

TransitOrderExportPolicyType2Type1 = Literal['default', 'full', 'partial']

TRANSIT_ORDER_EXPORT_POLICY_TYPE_2_TYPE_1_VALUES: set[TransitOrderExportPolicyType2Type1] = { 'default', 'full', 'partial',  }

def check_transit_order_export_policy_type_2_type_1(value: str) -> TransitOrderExportPolicyType2Type1:
    if value in TRANSIT_ORDER_EXPORT_POLICY_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRANSIT_ORDER_EXPORT_POLICY_TYPE_2_TYPE_1_VALUES!r}")
