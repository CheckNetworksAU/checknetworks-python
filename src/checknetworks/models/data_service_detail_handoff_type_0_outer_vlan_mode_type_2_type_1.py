from typing import Literal

DataServiceDetailHandoffType0OuterVlanModeType2Type1 = Literal['per_poi', 'single']

DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_OUTER_VLAN_MODE_TYPE_2_TYPE_1_VALUES: set[DataServiceDetailHandoffType0OuterVlanModeType2Type1] = { 'per_poi', 'single',  }

def check_data_service_detail_handoff_type_0_outer_vlan_mode_type_2_type_1(value: str) -> DataServiceDetailHandoffType0OuterVlanModeType2Type1:
    if value in DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_OUTER_VLAN_MODE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_OUTER_VLAN_MODE_TYPE_2_TYPE_1_VALUES!r}")
