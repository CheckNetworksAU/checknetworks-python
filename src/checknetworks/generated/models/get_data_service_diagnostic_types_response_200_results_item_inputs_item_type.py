from typing import Literal

GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItemType = Literal['boolean', 'enum', 'integer', 'string']

GET_DATA_SERVICE_DIAGNOSTIC_TYPES_RESPONSE_200_RESULTS_ITEM_INPUTS_ITEM_TYPE_VALUES: set[GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItemType] = { 'boolean', 'enum', 'integer', 'string',  }

def check_get_data_service_diagnostic_types_response_200_results_item_inputs_item_type(value: str) -> GetDataServiceDiagnosticTypesResponse200ResultsItemInputsItemType:
    if value in GET_DATA_SERVICE_DIAGNOSTIC_TYPES_RESPONSE_200_RESULTS_ITEM_INPUTS_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_DATA_SERVICE_DIAGNOSTIC_TYPES_RESPONSE_200_RESULTS_ITEM_INPUTS_ITEM_TYPE_VALUES!r}")
