from typing import Literal

GetDataOrderTimeslotsResponse200ResultNetwork = Literal['nbn', 'opticomm']

GET_DATA_ORDER_TIMESLOTS_RESPONSE_200_RESULT_NETWORK_VALUES: set[GetDataOrderTimeslotsResponse200ResultNetwork] = { 'nbn', 'opticomm',  }

def check_get_data_order_timeslots_response_200_result_network(value: str) -> GetDataOrderTimeslotsResponse200ResultNetwork:
    if value in GET_DATA_ORDER_TIMESLOTS_RESPONSE_200_RESULT_NETWORK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_ORDER_TIMESLOTS_RESPONSE_200_RESULT_NETWORK_VALUES!r}")
