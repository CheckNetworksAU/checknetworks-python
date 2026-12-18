from typing import Literal

DataServiceDetailHandoffType0PortStateType2Type1 = Literal['down', 'up', 'waiting_for_link']

DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_PORT_STATE_TYPE_2_TYPE_1_VALUES: set[DataServiceDetailHandoffType0PortStateType2Type1] = { 'down', 'up', 'waiting_for_link',  }

def check_data_service_detail_handoff_type_0_port_state_type_2_type_1(value: str) -> DataServiceDetailHandoffType0PortStateType2Type1:
    if value in DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_PORT_STATE_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_SERVICE_DETAIL_HANDOFF_TYPE_0_PORT_STATE_TYPE_2_TYPE_1_VALUES!r}")
