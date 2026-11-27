from typing import Literal

GetDataPoisResponse200ResultsItemNetworkType2Type1 = Literal['nbn', 'opticomm']

GET_DATA_POIS_RESPONSE_200_RESULTS_ITEM_NETWORK_TYPE_2_TYPE_1_VALUES: set[GetDataPoisResponse200ResultsItemNetworkType2Type1] = { 'nbn', 'opticomm',  }

def check_get_data_pois_response_200_results_item_network_type_2_type_1(value: str) -> GetDataPoisResponse200ResultsItemNetworkType2Type1:
    if value in GET_DATA_POIS_RESPONSE_200_RESULTS_ITEM_NETWORK_TYPE_2_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_POIS_RESPONSE_200_RESULTS_ITEM_NETWORK_TYPE_2_TYPE_1_VALUES!r}")
